"""Per-prompt reports: the reasoning trace, and what the middle layer predicted vs the final layer.

For every prompt <id> in <outdir>:
  <id>.md            readable report (GitHub renders it): summary, the final output, the middle
                     layer's teacher-forced guess at every step, and a table of disagreements
  <id>.csv           one row per generated token (GitHub renders CSV as a searchable table)
  <id>.summary.json  the numbers used by the index
and README.md, an index of all prompts.

write_prompt() is called by step 2 as each trace is processed; s7_export.py re-runs it after
steps 3-4 to add instructiveness and removal-test columns.
"""
import csv
import json
import os

import numpy as np

SHOW_DISAGREE = 60


def _vis(s):
    return s.replace("\n", "⏎").replace("\t", "⇥")


def _md_cell(s, n=None):
    s = _vis(s)
    if n is not None and len(s) > n:
        s = "…" + s[-n:]
    return "`" + s.replace("`", "ˋ").replace("|", "¦") + "`" if s.strip() else "`␣`"


def _safe(pid):
    return "".join(ch if ch.isalnum() or ch in "-_." else "_" for ch in pid)


def write_prompt(outdir, tr, c, tok, inst=None, removal=None):
    """tr: trace row, c: commitment record, inst: optional [T] instructiveness,
    removal: optional {pos: removal row}."""
    os.makedirs(outdir, exist_ok=True)
    pid, L, mid = c["id"], c["n_layers"], c["mid_layer"]
    tgt = c["target"].tolist()
    T = len(tgt)
    fin = c["topk_ids"][:, 0].tolist()
    prob = c["final_logprob"].exp().tolist()
    commit = c["commit_layer"].tolist()
    layers = list(c.get("lens_layers", [mid]))
    lens = c["lens_top1"].tolist() if "lens_top1" in c else None
    mi = layers.index(mid) if mid in layers else None
    mid_ids = lens[mi] if (lens is not None and mi is not None) else None
    dec = lambda ids: [tok.decode([i]) for i in ids]
    tok_s, fin_s = dec(tgt), dec(fin)
    lens_s = [dec(row) for row in lens] if lens is not None else []
    agree = (~c["mid_disagree"]).tolist()

    # ---- csv
    cols = ["pos", "token", "teacher_prob", "teacher_top1", "token_is_top1", "commit_layer",
            *[f"L{l}_top1" for l in layers], f"middle_L{mid}_agrees_with_final"]
    if inst is not None:
        cols.append("instructiveness")
    if removal:
        cols += ["removal_broke", "control_broke"]
    with open(os.path.join(outdir, _safe(pid) + ".csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for t in range(T):
            row = [t, _vis(tok_s[t]), f"{prob[t]:.4f}", _vis(fin_s[t]), tgt[t] == fin[t],
                   commit[t] if commit[t] <= L else "never",
                   *[_vis(ls[t]) for ls in lens_s], agree[t]]
            if inst is not None:
                row.append(f"{float(inst[t]):.4f}")
            if removal:
                r = removal.get(t)
                row += ([r["broke"], r.get("broke_control", "")] if r else ["", ""])
            w.writerow(row)

    # ---- summary
    top1 = [commit[t] <= L for t in range(T)]
    depths = [commit[t] / L for t in range(T) if top1[t]]
    S = dict(id=pid, correct=bool(tr.get("correct")), gold=tr.get("gold"), pred=tr.get("pred"),
             truncated=bool(tr.get("truncated", False)), tokens=T, n_layers=L, mid_layer=mid,
             mid_agree=float(np.mean(agree)) if T else float("nan"),
             median_commit_layer=float(np.median([commit[t] for t in range(T) if top1[t]])) if depths else None,
             late_commit_frac=float(np.mean([d > 0.75 for d in depths])) if depths else None)
    with open(os.path.join(outdir, _safe(pid) + ".summary.json"), "w") as f:
        json.dump(S, f)

    # ---- markdown
    ok = "✅ correct" if S["correct"] else ("❌ wrong" + (" (hit token limit)" if S["truncated"] else ""))
    md = [f"# {pid} — {ok}", "",
          f"**Gold** `{S['gold']}` · **Predicted** `{S['pred']}` · **Tokens** {T} · "
          f"**Layers** {L} · [token table]({_safe(pid)}.csv) · [all prompts](README.md)", "",
          "**Question**", ""]
    md += ["> " + l for l in tr.get("question", "").splitlines()] + [""]
    md += ["## Middle vs final layer", "",
           "| | |", "|---|---|",
           f"| Middle layer | {mid} of {L} |",
           f"| Middle layer's top-1 = final top-1 | {100 * S['mid_agree']:.1f}% of tokens |",
           f"| Median commitment layer | {S['median_commit_layer']} |",
           "| Tokens committing in the last 25% of layers | "
           + ("n/a" if S["late_commit_frac"] is None else f"{100 * S['late_commit_frac']:.1f}%") + " |",
           f"| Sampled tokens that were not the teacher's top-1 | {T - sum(top1)} |", ""]
    if lens_s:
        md += ["### Agreement with the final layer, by layer", "",
               "| Layer | " + " | ".join(f"L{l}" for l in layers) + f" | L{L} (final) |",
               "|---|" + "---|" * (len(layers) + 1),
               "| Top-1 = final top-1 | " + " | ".join(
                   f"{100 * np.mean([lens[i][t] == fin[t] for t in range(T)]):.1f}%" for i in range(len(layers)))
               + " | 100% |", ""]
    md += ["## What the model wrote (final layer)", "", "```text", tok.decode(tgt), "```", ""]
    if mid_ids is not None:
        md += [f"## What the middle layer (L{mid}) would have written at each step", "",
               "Teacher-forced: at every position the middle layer sees the real prefix and we decode",
               "its top-1 guess for the next token. Read it as \"the model's half-formed next token\".", "",
               "```text", tok.decode(mid_ids), "```", ""]
        dis = [t for t in range(T) if not agree[t]]
        md += [f"## Where the middle layer disagrees ({len(dis)} of {T} tokens"
               + (f", first {SHOW_DISAGREE} shown" if len(dis) > SHOW_DISAGREE else "") + ")", "",
               "| Pos | Context | Final layer wrote | Middle layer guessed | Commit layer | Teacher prob |",
               "|---:|---|---|---|---:|---:|"]
        for t in dis[:SHOW_DISAGREE]:
            ctx = tok.decode(tgt[max(0, t - 12):t])
            md.append(f"| {t} | {_md_cell(ctx, 40)} | {_md_cell(tok_s[t])} | {_md_cell(lens_s[mi][t])} | "
                      f"{commit[t] if commit[t] <= L else 'never'} | {prob[t]:.2f} |")
        md.append("")
    if removal:
        md += ["## Removal tests on this prompt", "",
               "| Pos | Removed → used | Depth | Answer after removal | Broken | Control broken |",
               "|---:|---|---:|---|---|---|"]
        for t, r in sorted(removal.items()):
            md.append(f"| {t} | {_md_cell(r['removed'])} → {_md_cell(r['replacement'])} | {r['depth']:.2f} | "
                      f"`{r['pred']}` | {'yes' if r['broke'] else 'no'} | "
                      f"{'' if 'broke_control' not in r else ('yes' if r['broke_control'] else 'no')} |")
        md.append("")
    with open(os.path.join(outdir, _safe(pid) + ".md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    return S


def write_index(outdir):
    rows = []
    for fn in sorted(os.listdir(outdir)):
        if fn.endswith(".summary.json"):
            with open(os.path.join(outdir, fn)) as f:
                rows.append(json.load(f))
    if not rows:
        return
    key = lambda r: (r["id"].split("-")[0], int(r["id"].split("-")[-1]) if r["id"].split("-")[-1].isdigit() else 0)
    rows.sort(key=key)
    acc = np.mean([r["correct"] for r in rows])
    agree = np.nanmean([r["mid_agree"] for r in rows])
    md = ["# Per-prompt reports", "",
          f"{len(rows)} prompts · teacher accuracy {100 * acc:.1f}% · "
          f"middle layer agrees with final on {100 * agree:.1f}% of tokens (mean over prompts)", "",
          "| Prompt | Result | Tokens | Middle = final | Median commit layer | Late-commit tokens | Table |",
          "|---|---|---:|---:|---:|---:|---|"]
    for r in rows:
        s = _safe(r["id"])
        res = "✅" if r["correct"] else ("❌ (limit)" if r.get("truncated") else "❌")
        lc = "" if r["late_commit_frac"] is None else f"{100 * r['late_commit_frac']:.0f}%"
        md.append(f"| [{r['id']}]({s}.md) | {res} | {r['tokens']} | {100 * r['mid_agree']:.0f}% | "
                  f"{r['median_commit_layer']} | {lc} | [csv]({s}.csv) |")
    with open(os.path.join(outdir, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
