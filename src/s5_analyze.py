"""Step 5: test the two hypotheses and write summary.json + plots.

H1 (cheap proxy):        late-committing tokens are more instructive   -> Spearman(depth, inst) > 0
H2 (correctness guard):  removing early-committing tokens breaks answers more often
                         -> break rate falls with depth, AUC(-depth -> broke) > 0.5
H3 (idea 2):             tokens where the middle layer disagrees with the final layer are more instructive

Confidence is the main confound (early commitment ~ high final probability), so every
test is repeated controlling for the teacher's final log-probability.
"""
import argparse
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
from scipy.stats import mannwhitneyu, rankdata, spearmanr
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

from common import read_jsonl


def partial_spearman(x, y, z):
    rx, ry, rz = (rankdata(v) for v in (x, y, z))
    A = np.c_[rz, np.ones_like(rz)]
    res = lambda r: r - A @ np.linalg.lstsq(A, r, rcond=None)[0]
    return spearmanr(res(rx), res(ry))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--commitment", default="runs/commitment.pt")
    ap.add_argument("--instructiveness", default="runs/instructiveness.pt")
    ap.add_argument("--removal", default="runs/removal.jsonl")
    ap.add_argument("--outdir", default="runs/analysis")
    ap.add_argument("--bins", type=int, default=5)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)

    inst = {r["id"]: r for r in torch.load(a.instructiveness)}
    rows = []
    for c in torch.load(a.commitment):
        r = inst.get(c["id"])
        if r is None:
            continue
        L = c["n_layers"]
        topk_inst = r["inst_topk"]
        for j in range(len(c["target"])):
            rows.append(dict(
                id=c["id"], pos=j, correct=c["correct"],
                commit_layer=int(c["commit_layer"][j]), depth=c["commit_layer"][j].item() / L,
                final_is_top1=bool(c["final_is_top1"][j]),
                final_logprob=c["final_logprob"][j].item(), entropy=c["entropy"][j].item(),
                mid_disagree=bool(c["mid_disagree"][j]),
                inst=r["inst_target"][j].item(),
                inst_max_topk=topk_inst[j].max().item(),
            ))
    df = pd.DataFrame(rows)
    scale = np.median(np.abs(df["inst"])) or 1.0     # one global scale (score units)
    df["inst"] /= scale
    df["inst_max_topk"] /= scale
    df.to_csv(os.path.join(a.outdir, "positions.csv"), index=False)

    d = df[df.final_is_top1]
    S = dict(n_traces=int(df.id.nunique()), n_positions=int(len(df)),
             n_top1_positions=int(len(d)), inst_global_scale=float(scale))
    fd = [(r["fd_cos"], r["fd_rel"]) for r in inst.values() if "fd_cos" in r]
    if fd:
        S["jvp_vs_finite_diff"] = dict(min_cosine=min(f[0] for f in fd), max_rel_err=max(f[1] for f in fd))

    # H1
    rho, p = spearmanr(d.depth, d.inst)
    prho, pp = partial_spearman(d.depth.values, d.inst.values, d.final_logprob.values)
    S["H1_depth_vs_inst"] = dict(spearman=rho, p=p, partial_spearman_ctrl_confidence=prho, partial_p=pp)
    rho2, p2 = spearmanr(d.depth, d.inst_max_topk)
    S["H1b_depth_vs_max_inst_among_candidates"] = dict(spearman=rho2, p=p2)

    # H3
    g1, g0 = d[d.mid_disagree].inst, d[~d.mid_disagree].inst
    if len(g1) and len(g0):
        u = mannwhitneyu(g1, g0, alternative="greater")
        S["H3_mid_disagree_vs_inst"] = dict(
            n_disagree=int(len(g1)), median_inst_disagree=float(g1.median()),
            median_inst_agree=float(g0.median()), mannwhitney_p_greater=float(u.pvalue),
            partial_spearman_ctrl_confidence=partial_spearman(
                d.mid_disagree.values.astype(float), d.inst.values, d.final_logprob.values)[0])

    # depth-bin table for H1
    d = d.assign(bin=np.minimum((d.depth * a.bins).astype(int), a.bins - 1))
    tab = d.groupby("bin").agg(n=("inst", "size"), inst_mean=("inst", "mean"),
                               inst_se=("inst", lambda x: x.std() / np.sqrt(len(x))),
                               final_prob_mean=("final_logprob", lambda x: np.exp(x).mean()))
    S["depth_bins"] = tab.reset_index().to_dict("records")

    fig, ax = plt.subplots(1, 2 if os.path.exists(a.removal) else 1, figsize=(11, 4), squeeze=False)
    ax[0, 0].errorbar(tab.index, tab.inst_mean, yerr=tab.inst_se, marker="o")
    ax[0, 0].set(xlabel=f"commitment depth bin (0 = earliest, {a.bins - 1} = last layer)",
                 ylabel="instructiveness (global units)", title="H1: are late tokens more instructive?")

    # H2
    if os.path.exists(a.removal):
        rm = pd.DataFrame(read_jsonl(a.removal))
        rm = rm.merge(df[["id", "pos", "final_logprob", "inst"]], on=["id", "pos"], how="left")
        rm["bin"] = np.minimum((rm.depth * a.bins).astype(int), a.bins - 1)
        bt = rm.groupby("bin").agg(n=("broke", "size"), break_rate=("broke", "mean"))
        if "broke_control" in rm.columns:
            bt["control_rate"] = rm.groupby("bin").broke_control.mean()
            bt["excess"] = bt.break_rate - bt.control_rate
        H2 = dict(overall_break_rate=float(rm.broke.mean()), bins=bt.reset_index().to_dict("records"))
        if "broke_control" in rm.columns:
            H2["control_break_rate"] = float(rm.broke_control.mean())
        if rm.broke.nunique() == 2:
            y = rm.broke.astype(int)
            H2["auc_early_commit_predicts_break"] = roc_auc_score(y, -rm.depth)
            H2["auc_confidence_predicts_break"] = roc_auc_score(y, rm.final_logprob)
            H2["auc_instructiveness_predicts_break"] = roc_auc_score(y, rm.inst)
            X = rm[["depth", "final_logprob"]].values
            X = (X - X.mean(0)) / X.std(0).clip(1e-9)
            lr = LogisticRegression().fit(X, y)
            H2["logit_coef_std"] = dict(depth=float(lr.coef_[0, 0]), final_logprob=float(lr.coef_[0, 1]))
        S["H2_removal"] = H2
        ax[0, 1].bar(bt.index, bt.break_rate)
        ax[0, 1].set(xlabel="commitment depth bin", ylabel="fraction of answers broken",
                     title="H2: does removing early tokens break answers?")

    fig.tight_layout()
    fig.savefig(os.path.join(a.outdir, "plots.png"), dpi=130)
    with open(os.path.join(a.outdir, "summary.json"), "w") as f:
        json.dump(S, f, indent=2, default=float)
    print(json.dumps(S, indent=2, default=float))


if __name__ == "__main__":
    main()
