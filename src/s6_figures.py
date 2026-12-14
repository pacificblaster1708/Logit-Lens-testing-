"""Step 6: paper-ready appendix material (NeurIPS text width = 5.5 in).

Writes to --outdir (default runs/paper/):
  fig1_commitment_distribution.pdf   where tokens commit, and the confidence confound
  fig2_instructiveness_vs_depth.pdf  H1, raw and confidence-controlled
  fig3_removal.pdf                   H2, break rate by depth (Wilson 95% CI) + ROC curves
  fig4_mid_disagreement.pdf          H3, ECDFs of instructiveness
  fig5_token_example.pdf             one trace, tokens shaded by commitment depth
  table_stats.tex                    all statistics with trace-level cluster-bootstrap 95% CIs
  examples_removal.tex               worked removal examples
  examples_tokens.tex                the fig5 trace as native LaTeX \\colorbox tokens
  captions.md                        draft captions with the numbers filled in
  (+ .png previews of every figure)

Positions inside one trace are not independent, so every CI resamples whole traces
(cluster bootstrap), never individual tokens.
"""
import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle
from scipy.stats import rankdata, spearmanr
from sklearn.metrics import roc_auc_score, roc_curve

from common import read_jsonl

# ---------------------------------------------------------------- style
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"     # categorical slots 1-3 (CVD-validated order)
INK, MUTED, GRID, AXIS = "#1f1f1f", "#6b6b6b", "#e7e7e7", "#c2c2c2"
SEQ = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]  # blue ramp
SEQ_CMAP = LinearSegmentedColormap.from_list("seqblue", SEQ)
W_FULL = 5.5

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "Nimbus Roman", "TeX Gyre Termes", "STIXGeneral", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8, "xtick.labelsize": 7,
    "ytick.labelsize": 7, "legend.fontsize": 7, "legend.frameon": False,
    "axes.edgecolor": AXIS, "axes.linewidth": 0.6, "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.major.size": 2.5, "ytick.major.size": 2.5,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRID, "grid.linewidth": 0.5,
    "axes.axisbelow": True, "lines.linewidth": 1.2, "pdf.fonttype": 42, "ps.fonttype": 42,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})


def panel_label(ax, s):
    ax.text(0.0, 1.06, s, transform=ax.transAxes, fontweight="bold", fontsize=9, va="bottom", ha="left")


def save(fig, outdir, name):
    fig.savefig(os.path.join(outdir, name + ".pdf"))
    fig.savefig(os.path.join(outdir, name + ".png"), dpi=200)
    plt.close(fig)


# ---------------------------------------------------------------- stats helpers
def rank_resid(y, z):
    ry, rz = rankdata(y), rankdata(z)
    A = np.c_[rz, np.ones_like(rz)]
    return ry - A @ np.linalg.lstsq(A, ry, rcond=None)[0]


def partial_spearman(x, y, z):
    return spearmanr(rank_resid(x, z), rank_resid(y, z))[0]


def wilson(k, n, z=1.96):
    if n == 0:
        return np.nan, np.nan, np.nan
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, c - h, c + h


def cluster_boot(df, stat, B, seed=0):
    """Point estimate + 95% percentile CI, resampling whole traces."""
    groups = list(df.groupby("id").indices.values())
    rng = np.random.default_rng(seed)
    est = stat(df)
    vals = []
    for _ in range(B):
        pick = rng.integers(0, len(groups), len(groups))
        sub = df.iloc[np.concatenate([groups[i] for i in pick])]
        try:
            v = stat(sub)
        except ValueError:
            continue
        if np.isfinite(v):
            vals.append(v)
    lo, hi = (np.percentile(vals, [2.5, 97.5]) if vals else (np.nan, np.nan))
    return est, lo, hi


def fmt_ci(t, nd=3):
    e, lo, hi = t
    return f"{e:.{nd}f} [{lo:.{nd}f}, {hi:.{nd}f}]"


# ---------------------------------------------------------------- data
def load_positions(commit_path, inst_path):
    inst = {r["id"]: r for r in torch.load(inst_path)}
    rows, meta = [], {}
    for c in torch.load(commit_path):
        r = inst.get(c["id"])
        if r is None:
            continue
        L = c["n_layers"]
        meta[c["id"]] = c
        for j in range(len(c["target"])):
            rows.append(dict(
                id=c["id"], pos=j, correct=c["correct"], L=L,
                commit_layer=int(c["commit_layer"][j]), depth=c["commit_layer"][j].item() / L,
                final_is_top1=bool(c["final_is_top1"][j]),
                final_logprob=c["final_logprob"][j].item(),
                mid_disagree=bool(c["mid_disagree"][j]),
                inst=r["inst_target"][j].item(), target=int(c["target"][j])))
    df = pd.DataFrame(rows)
    scale = float(np.median(np.abs(df.inst))) or 1.0
    df["inst"] /= scale
    return df, meta, scale


def tex_escape(s):
    rep = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
           "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    return "".join(rep.get(ch, ch) for ch in s)


# ---------------------------------------------------------------- figures
def fig_distribution(d, L, outdir):
    fig, ax = plt.subplots(1, 2, figsize=(W_FULL, 1.85))
    cnt = d.commit_layer.value_counts().reindex(range(1, L + 1), fill_value=0)
    ax[0].bar(cnt.index, cnt.values / cnt.sum() * 100, width=0.8, color=BLUE, linewidth=0)
    ax[0].set(xlabel="Commitment layer", ylabel="Tokens (%)", xlim=(0.3, L + 0.7))
    panel_label(ax[0], "(a)")

    g = d.assign(p=np.exp(d.final_logprob)).groupby("commit_layer").p
    q = g.quantile([0.25, 0.5, 0.75]).unstack()
    n = g.size()
    q = q[n >= 30]
    ax[1].fill_between(q.index, q[0.25], q[0.75], color=BLUE, alpha=0.18, linewidth=0)
    ax[1].plot(q.index, q[0.5], color=BLUE, marker="o", markersize=2.5)
    ax[1].set(xlabel="Commitment layer", ylabel="Teacher probability of token", ylim=(0, 1.02),
              xlim=(0.3, L + 0.7))
    panel_label(ax[1], "(b)")
    fig.tight_layout(w_pad=2.0)
    save(fig, outdir, "fig1_commitment_distribution")


def fig_inst_depth(d, L, outdir, min_n):
    d = d.assign(resid=rank_resid(d.inst.values, d.final_logprob.values) / len(d))
    fig, ax = plt.subplots(1, 2, figsize=(W_FULL, 1.85))
    g = d.groupby("commit_layer")
    n = g.size()
    keep = n[n >= min_n].index

    q = g.inst.quantile([0.25, 0.5, 0.75]).unstack().loc[keep]
    ax[0].fill_between(q.index, q[0.25], q[0.75], color=BLUE, alpha=0.18, linewidth=0, label="IQR")
    ax[0].plot(q.index, q[0.5], color=BLUE, marker="o", markersize=2.5, label="Median")
    ax[0].axhline(0, color=AXIS, linewidth=0.6)
    ax[0].set(xlabel="Commitment layer", ylabel="Instructiveness (global units)", xlim=(0.3, L + 0.7))
    ax[0].legend(loc="upper left")
    panel_label(ax[0], "(a)")

    m = g.resid.mean().loc[keep]
    se = (g.resid.std() / np.sqrt(n)).loc[keep]
    ax[1].fill_between(m.index, m - 1.96 * se, m + 1.96 * se, color=ORANGE, alpha=0.2, linewidth=0)
    ax[1].plot(m.index, m, color=ORANGE, marker="o", markersize=2.5)
    ax[1].axhline(0, color=AXIS, linewidth=0.6)
    ax[1].set(xlabel="Commitment layer", ylabel="Instructiveness rank,\nconfidence removed",
              xlim=(0.3, L + 0.7))
    panel_label(ax[1], "(b)")
    fig.tight_layout(w_pad=2.0)
    save(fig, outdir, "fig2_instructiveness_vs_depth")


def fig_removal(rm, outdir, bins):
    fig, ax = plt.subplots(1, 2, figsize=(W_FULL, 2.1), gridspec_kw=dict(width_ratios=[1.25, 1]))
    rm = rm.assign(bin=np.minimum((rm.depth * bins).astype(int), bins - 1))
    idx = sorted(rm.bin.unique())
    grp = dict(list(rm.groupby("bin")))
    ctrl = "broke_control" in rm.columns
    w = 0.34 if ctrl else 0.62

    def bars(col, xoff, color, label):
        st = [wilson(int(grp[i][col].sum()), len(grp[i])) for i in idx]
        p = np.array([t[0] for t in st]) * 100
        lo = np.array([t[1] for t in st]) * 100
        hi = np.array([t[2] for t in st]) * 100
        x = np.array(idx) + xoff
        ax[0].bar(x, p, width=w, color=color, linewidth=0, label=label)
        ax[0].errorbar(x, p, yerr=[p - lo, hi - p], fmt="none", ecolor=INK, elinewidth=0.7, capsize=1.8)

    if ctrl:
        bars("broke", -0.18, BLUE, "Token removed")
        bars("broke_control", 0.18, "#b5b5b5", "Control (original token)")
        ax[0].legend(loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2, handlelength=1.0,
                     borderaxespad=0.1, columnspacing=1.0)
    else:
        bars("broke", 0.0, BLUE, None)
        ax[0].axhline(rm.broke.mean() * 100, color=MUTED, linewidth=0.7, linestyle=(0, (3, 2)))
        ax[0].text(idx[-1] + 0.45, rm.broke.mean() * 100, "all", color=MUTED, fontsize=6.5,
                   va="bottom", ha="right")
    stats = [(None, None, None, len(grp[i])) for i in idx]
    edges = np.linspace(0, 1, bins + 1)
    ax[0].set_xticks(idx, [f"{edges[i]:.1f}–{edges[i + 1]:.1f}\nn={s[3]}" for i, s in zip(idx, stats)])
    ax[0].set(xlabel="Commitment depth (layer / L)", ylabel="Answers broken (%)")
    panel_label(ax[0], "(a)")

    ax[1].grid(axis="both")
    ax[1].plot([0, 1], [0, 1], color=AXIS, linewidth=0.7, linestyle=(0, (3, 2)))
    y = rm.broke.astype(int)
    if y.nunique() == 2:
        for score, name, col in ((-rm.depth, "Early commit.", BLUE),
                                 (rm.final_logprob, "Confidence", ORANGE),
                                 (rm.inst, "Instructiveness", AQUA)):
            fpr, tpr, _ = roc_curve(y, score)
            ax[1].plot(fpr, tpr, color=col, label=f"{name}  {roc_auc_score(y, score):.2f}")
        ax[1].legend(loc="lower right", handlelength=1.2, title="AUC", title_fontsize=7,
                     borderaxespad=0.2, labelspacing=0.3)
    ax[1].set(xlabel="False positive rate", ylabel="True positive rate", xlim=(0, 1), ylim=(0, 1.01))
    panel_label(ax[1], "(b)")
    fig.tight_layout(w_pad=2.0)
    save(fig, outdir, "fig3_removal")


def fig_mid(d, outdir):
    fig, ax = plt.subplots(figsize=(W_FULL / 2, 1.85))
    lo, hi = np.percentile(d.inst, [1, 99])
    for mask, name, col in ((~d.mid_disagree, "Middle layer agrees", BLUE),
                            (d.mid_disagree, "Middle layer disagrees", ORANGE)):
        x = np.sort(d.inst[mask].clip(lo, hi))
        if len(x):
            ax.plot(x, np.arange(1, len(x) + 1) / len(x), color=col, label=f"{name} (n={len(x):,})")
    ax.grid(axis="both")
    ax.set(xlabel="Instructiveness (global units)", ylabel="Cumulative fraction", ylim=(0, 1.01))
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), handlelength=1.2, borderaxespad=0.1)
    fig.tight_layout()
    save(fig, outdir, "fig4_mid_disagreement")


def token_strings(tok, ids):
    out = []
    for t in ids:
        s = tok.decode([t])
        out.append(s)
    return out


def fig_tokens(df, meta, tok, outdir, example_id, max_tokens, inst_q):
    pool = df[df.correct] if df.correct.any() else df      # fall back if no answer was correct
    cand = pool.groupby("id").agg(n=("pos", "size"), late=("depth", lambda x: (x > 0.75).mean()))
    if example_id is None:
        ok = cand[(cand.n >= 40) & (cand.n <= max_tokens)]
        example_id = (ok if len(ok) else cand).late.idxmax()
    sub = df[df.id == example_id].sort_values("pos").head(max_tokens)
    L = int(sub.L.iloc[0])
    thr = np.quantile(df.inst, inst_q)
    toks = token_strings(tok, sub.target.tolist())

    size, cw = 6.6, 0.6 * 6.6 / 72        # monospace char width in inches
    max_chars = int((W_FULL - 0.1) / cw)
    lines, cur, n = [], [], 0
    for s, depth, ins, top1 in zip(toks, sub.depth, sub.inst, sub.final_is_top1):
        brk = "\n" in s
        s = s.replace("\n", "")
        if n + len(s) > max_chars and cur:
            lines.append(cur); cur, n = [], 0
        if s:
            cur.append((s, depth if top1 else np.nan, ins >= thr)); n += len(s)
        if brk:
            lines.append(cur); cur, n = [], 0
    if cur:
        lines.append(cur)
    lines = [l for l in lines if l] or [[("", np.nan, False)]]

    lh = 0.16
    H = lh * len(lines) + 0.45
    fig = plt.figure(figsize=(W_FULL, H))
    ax = fig.add_axes([0, 0.38 / H, 1, 1 - 0.38 / H])
    ax.set_xlim(0, W_FULL); ax.set_ylim(len(lines) * lh, 0); ax.axis("off")
    for li, line in enumerate(lines):
        x = 0.02
        for s, depth, instr in line:
            w = len(s) * cw
            col = "#f2f2f2" if np.isnan(depth) else SEQ_CMAP(depth)
            ax.add_patch(Rectangle((x, li * lh + 0.012), w - 0.006, lh - 0.03, color=col, linewidth=0))
            dark = (not np.isnan(depth)) and depth > 0.55
            ax.text(x, li * lh + lh / 2, s, family="DejaVu Sans Mono", fontsize=size, va="center",
                    color="white" if dark else INK)
            if instr:
                ax.add_patch(Rectangle((x, li * lh + 0.012), w - 0.006, lh - 0.03, fill=False,
                                       edgecolor=ORANGE, linewidth=1.0))
            x += w
    cax = fig.add_axes([0.06, 0.12 / H, 0.42, 0.07 / H])
    cb = fig.colorbar(plt.cm.ScalarMappable(cmap=SEQ_CMAP, norm=plt.Normalize(0, 1)), cax=cax,
                      orientation="horizontal")
    cb.outline.set_visible(False)
    cb.set_ticks([0, 0.5, 1], labels=["early (layer 1)", "", f"late (layer {L})"])
    cb.ax.tick_params(labelsize=6.5, length=0)
    fig.add_artist(Rectangle((0.56, 0.12 / H), 0.02, 0.07 / H, fill=False, edgecolor=ORANGE,
                             linewidth=1.0, transform=fig.transFigure))
    fig.text(0.59, 0.155 / H, f"top {100 * (1 - inst_q):.0f}% most instructive tokens", fontsize=6.5,
             va="center")
    if not sub.final_is_top1.all():
        fig.add_artist(Rectangle((0.56, 0.02 / H), 0.02, 0.07 / H, color="#f2f2f2",
                                 transform=fig.transFigure, linewidth=0))
        fig.text(0.59, 0.055 / H, "sampled token was not the teacher's top-1", fontsize=6.5, va="center")
    save(fig, outdir, "fig5_token_example")

    # native LaTeX version
    nb = len(SEQ)
    tex = ["% requires \\usepackage{xcolor}",
           *[f"\\definecolor{{cd{i}}}{{HTML}}{{{c[1:]}}}" for i, c in enumerate(SEQ)],
           "\\definecolor{cdna}{HTML}{F2F2F2}",
           "\\newcommand{\\tk}[2]{{\\setlength{\\fboxsep}{0.6pt}\\colorbox{#1}{\\strut\\texttt{#2}}}}",
           "\\definecolor{cdinst}{HTML}{F47230}",
           "\\newcommand{\\tki}[2]{{\\setlength{\\fboxsep}{0.2pt}\\setlength{\\fboxrule}{0.8pt}"
           "\\fcolorbox{cdinst}{#1}{\\strut\\texttt{#2}}}}",
           "{\\footnotesize\\raggedright"]
    for s, depth, ins, top1 in zip(toks, sub.depth, sub.inst, sub.final_is_top1):
        brk = "\n" in s
        s2 = tex_escape(s.replace("\n", "")).replace(" ", "\\ ")
        if s2:
            c = "cdna" if not top1 else f"cd{min(int(depth * nb), nb - 1)}"
            txt = s2 if not (top1 and depth > 0.55) else f"\\textcolor{{white}}{{{s2}}}"
            if ins >= thr:
                tex.append(f"\\tki{{{c}}}{{{txt}}}\\allowbreak")
            else:
                tex.append(f"\\tk{{{c}}}{{{txt}}}\\allowbreak")
        if brk:
            tex.append("\\\\")
    tex.append("\\par}")
    with open(os.path.join(outdir, "examples_tokens.tex"), "w") as f:
        f.write("\n".join(tex) + "\n")
    return example_id


def removal_examples(rm, outdir, k):
    if "context" not in rm.columns:
        return []
    picks = []
    picks += list(rm[rm.broke].sort_values("depth").head(k).itertuples())
    picks += list(rm[~rm.broke].sort_values("depth", ascending=False).head(k).itertuples())
    counter = rm[rm.broke & (rm.depth > 0.75)]
    if len(counter):
        picks.append(next(counter.sort_values("depth", ascending=False).itertuples()))

    def short(s, n, tail=True):
        s = " ".join(s.split())
        return ("…" + s[-n:].split(" ", 1)[-1]) if (tail and len(s) > n) else (s[:n] + "…" if len(s) > n else s)

    VS, ELL = "\\textvisiblespace", "\\ldots{}"
    num = lambda v: "--" if v is None else tex_escape(str(v)).replace("-", "$-$")
    rows = ["% requires \\usepackage{booktabs,tabularx}",
            "\\begin{tabularx}{\\textwidth}{@{}X c c c c@{}}", "\\toprule",
            "Context before the removed token & Removed $\\to$ used & Depth & Answer (orig.\\,/\\,new) & Broken \\\\",
            "\\midrule"]
    for r in picks:
        ctx = tex_escape(short(r.context, 90)).replace("…", ELL)
        rows.append(f"{ctx} & "
                    f"\\texttt{{{tex_escape(r.removed.strip()) or VS}}} $\\to$ "
                    f"\\texttt{{{tex_escape(r.replacement.strip()) or VS}}} & "
                    f"{r.depth:.2f} & {num(r.orig_pred)}\\,/\\,{num(r.pred)} & "
                    f"{'yes' if r.broke else 'no'} \\\\")
    rows += ["\\bottomrule", "\\end{tabularx}"]
    with open(os.path.join(outdir, "examples_removal.tex"), "w") as f:
        f.write("\n".join(rows) + "\n")
    # long-form version with full continuations, for a second appendix page
    with open(os.path.join(outdir, "examples_removal_full.md"), "w") as f:
        for i, r in enumerate(picks, 1):
            f.write(f"### Example {i}: removed `{r.removed}` → `{r.replacement}` "
                    f"(depth {r.depth:.2f}, broken: {'yes' if r.broke else 'no'})\n\n"
                    f"**Context:** …{' '.join(r.context.split())}\n\n"
                    f"**Original continuation:** {short(r.orig_continuation, 600, tail=False)}\n\n"
                    f"**After removal:** {short(r.new_continuation, 600, tail=False)}\n\n"
                    f"Gold {r.gold} · original {r.orig_pred} · new {r.pred}\n\n")
    return picks


TEX_LABEL = {
    "H1 Spearman(depth, inst)": r"H1: $\rho_s$(commit depth, instructiveness)",
    "H1 partial, controlling confidence": r"H1: same, partial on teacher confidence",
    "Spearman(depth, confidence)": r"$\rho_s$(commit depth, teacher log-prob)",
    "H3 partial(mid disagree, inst | confidence)": r"H3: partial $\rho_s$(mid/final disagree, instructiveness)",
    "H3 median inst: disagree - agree": r"H3: median instructiveness, disagree $-$ agree",
    "H2 AUC early commitment -> broken": r"H2: AUC, early commitment $\to$ broken",
    "H2 AUC confidence -> broken": r"H2: AUC, teacher confidence $\to$ broken",
    "H2 AUC instructiveness -> broken": r"H2: AUC, instructiveness $\to$ broken",
    "H2 AUC gain, depth over confidence": r"H2: AUC gain, depth over confidence",
    "H2 break rate, earliest - latest bin": r"H2: break rate, earliest $-$ latest depth bin",
    "H2 excess break rate over control, all": r"H2: break rate $-$ control, all positions",
    "H2 excess break rate over control, earliest bin": r"H2: break rate $-$ control, earliest bin",
    "H2 excess break rate over control, latest bin": r"H2: break rate $-$ control, latest bin",
}


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tokenizer", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
    ap.add_argument("--commitment", default="runs/commitment.pt")
    ap.add_argument("--instructiveness", default="runs/instructiveness.pt")
    ap.add_argument("--removal", default="runs/removal.jsonl")
    ap.add_argument("--outdir", default="runs/paper")
    ap.add_argument("--bins", type=int, default=5)
    ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--min_n", type=int, default=30, help="hide layers with fewer tokens in line plots")
    ap.add_argument("--example_id", default=None)
    ap.add_argument("--example_tokens", type=int, default=160)
    ap.add_argument("--inst_quantile", type=float, default=0.9)
    ap.add_argument("--n_examples", type=int, default=2)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(a.tokenizer)

    df, meta, scale = load_positions(a.commitment, a.instructiveness)
    d = df[df.final_is_top1].reset_index(drop=True)
    L = int(df.L.max())
    B = a.boot
    print(f"{df.id.nunique()} traces, {len(df):,} tokens ({len(d):,} teacher-top-1); bootstrap B={B}")

    S = {}
    S["H1 Spearman(depth, inst)"] = cluster_boot(d, lambda x: spearmanr(x.depth, x.inst)[0], B)
    S["H1 partial, controlling confidence"] = cluster_boot(
        d, lambda x: partial_spearman(x.depth.values, x.inst.values, x.final_logprob.values), B)
    S["Spearman(depth, confidence)"] = cluster_boot(d, lambda x: spearmanr(x.depth, x.final_logprob)[0], B)
    S["H3 partial(mid disagree, inst | confidence)"] = cluster_boot(
        d, lambda x: partial_spearman(x.mid_disagree.values.astype(float), x.inst.values, x.final_logprob.values), B)
    S["H3 median inst: disagree - agree"] = cluster_boot(
        d, lambda x: x.inst[x.mid_disagree].median() - x.inst[~x.mid_disagree].median(), B)

    fig_distribution(d, L, a.outdir)
    fig_inst_depth(d, L, a.outdir, a.min_n)
    fig_mid(d, a.outdir)
    ex_id = fig_tokens(df, meta, tok, a.outdir, a.example_id, a.example_tokens, a.inst_quantile)

    rm = None
    if os.path.exists(a.removal):
        rm = pd.DataFrame(read_jsonl(a.removal))
        rm = rm.merge(df[["id", "pos", "final_logprob", "inst"]], on=["id", "pos"], how="left")
        fig_removal(rm, a.outdir, a.bins)
        removal_examples(rm, a.outdir, a.n_examples)
        if rm.broke.nunique() == 2:
            auc = lambda col, sign=1: (lambda x: roc_auc_score(x.broke.astype(int), sign * x[col]))
            S["H2 AUC early commitment -> broken"] = cluster_boot(rm, auc("depth", -1), B)
            S["H2 AUC confidence -> broken"] = cluster_boot(rm, auc("final_logprob"), B)
            S["H2 AUC instructiveness -> broken"] = cluster_boot(rm, auc("inst"), B)
            S["H2 AUC gain, depth over confidence"] = cluster_boot(
                rm, lambda x: auc("depth", -1)(x) - auc("final_logprob")(x), B)
        lo_b, hi_b = rm[rm.depth < 1 / a.bins], rm[rm.depth >= 1 - 1 / a.bins]
        if len(lo_b) and len(hi_b):
            S["H2 break rate, earliest - latest bin"] = cluster_boot(
                rm, lambda x: x.broke[x.depth < 1 / a.bins].mean() - x.broke[x.depth >= 1 - 1 / a.bins].mean(), B)
        if "broke_control" in rm.columns:
            ex = lambda x: x.broke.mean() - x.broke_control.mean()
            S["H2 excess break rate over control, all"] = cluster_boot(rm, ex, B)
            if len(lo_b):
                S["H2 excess break rate over control, earliest bin"] = cluster_boot(
                    rm, lambda x: ex(x[x.depth < 1 / a.bins]), B)
            if len(hi_b):
                S["H2 excess break rate over control, latest bin"] = cluster_boot(
                    rm, lambda x: ex(x[x.depth >= 1 - 1 / a.bins]), B)

    # table
    lines = ["% requires \\usepackage{booktabs}", "\\begin{tabular}{@{}lr@{}}", "\\toprule",
             "Quantity & Estimate [95\\% CI] \\\\", "\\midrule"]
    for k, v in S.items():
        lines.append(f"{TEX_LABEL.get(k, tex_escape(k))} & {fmt_ci(v).replace('-', '$-$')} \\\\")
    lines += ["\\midrule",
              f"Traces / tokens & {df.id.nunique():,} / {len(df):,} \\\\",
              f"Removal tests & {0 if rm is None else len(rm):,} \\\\",
              "\\bottomrule", "\\end{tabular}"]
    with open(os.path.join(a.outdir, "table_stats.tex"), "w") as f:
        f.write("\n".join(lines) + "\n")

    g = lambda k: fmt_ci(S[k], 2) if k in S else "n/a"
    cap = f"""# Draft captions (numbers filled from this run; edit freely)

**Figure 1.** Where teacher tokens commit. (a) Share of generated tokens by commitment layer, the
earliest layer from which the logit-lens top-1 prediction equals the emitted token at every later
layer. (b) Median teacher probability of the emitted token per commitment layer (band: IQR). Early
commitment goes with high confidence (Spearman {g('Spearman(depth, confidence)')}), so the analyses
below also report results controlling for confidence. Layers with fewer than {a.min_n} tokens are omitted.

**Figure 2.** Instructiveness against commitment layer. (a) Median and IQR of the exact
(JVP) instructiveness score, in global units (score / median |score|). (b) Mean rank of
instructiveness after regressing out the rank of teacher confidence (band: 95% CI).
Spearman {g('H1 Spearman(depth, inst)')}; partial, controlling for confidence
{g('H1 partial, controlling confidence')}. CIs resample whole traces.

**Figure 3.** Removing a single token. (a) Fraction of originally correct answers that become
wrong when the emitted token is banned and the teacher continues, by commitment depth; grey bars
are the control, continuing from the same prefix with the original token under the same sampling
(error bars: Wilson 95% CI). Excess over control, earliest bin
{g('H2 excess break rate over control, earliest bin')}; latest bin
{g('H2 excess break rate over control, latest bin')}. (b) ROC for predicting a broken answer.
AUC, early commitment {g('H2 AUC early commitment -> broken')}; teacher confidence
{g('H2 AUC confidence -> broken')}; instructiveness {g('H2 AUC instructiveness -> broken')}.

**Figure 4.** Instructiveness of tokens where the middle layer's top-1 prediction agrees or
disagrees with the final layer (ECDF, clipped to the 1st–99th percentile). Partial Spearman,
controlling for confidence: {g('H3 partial(mid disagree, inst | confidence)')}.

**Figure 5.** One GSM8K trace (`{ex_id}`), each token shaded by its commitment layer;
orange-outlined tokens are in the top {100 * (1 - a.inst_quantile):.0f}% of instructiveness across all
traces.
"""
    with open(os.path.join(a.outdir, "captions.md"), "w") as f:
        f.write(cap)
    for k, v in S.items():
        print(f"{k:45s} {fmt_ci(v)}")
    print("wrote", a.outdir)


if __name__ == "__main__":
    main()
