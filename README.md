# commit-depth

Does *when* a teacher token is decided (its logit-lens commitment layer) tell us whether that
token is instructive to a student, or whether removing it would break the answer?

## Hypotheses

| | Claim | Test | Supported if |
|---|---|---|---|
| **H1** cheap proxy | Late-committing tokens are more instructive | Spearman(depth, instructiveness) | ρ > 0, and still > 0 when controlling for teacher confidence |
| **H2** correctness guard | Removing early-committing tokens breaks answers more often | Remove a token, continue greedily, re-check the answer | Break rate falls with depth; AUC(early → broke) > 0.5 and beats confidence alone |
| **H3** mid/final disagreement | Tokens where layer L/2's top-1 ≠ final top-1 are more instructive | Mann-Whitney + partial Spearman | p < 0.05, positive partial correlation |

**Main confound:** early commitment strongly correlates with high final probability. Every test
also reports a version controlling for `final_logprob`. If an effect disappears once confidence
is controlled for, commitment depth adds nothing beyond plain confidence.

## Pipeline

| Step | Script | Output |
|---|---|---|
| 1 | `s1_generate.py` – teacher traces on GSM8K test | `traces.jsonl` |
| 2 | `s2_commitment.py` – logit-lens commitment layer + mid/final disagreement per token | `commitment.pt` |
| 3 | `s3_instructiveness.py` – exact JVP score on the proxy student (fp32) with a finite-difference check | `instructiveness.pt` |
| 4 | `s4_removal.py` – ban the chosen token, continue greedily, check the answer (stratified by depth) | `removal.jsonl` |
| 5 | `s5_analyze.py` – quick statistics and plots | `analysis/summary.json`, `analysis/plots.png`, `analysis/positions.csv` |
| 6 | `s6_figures.py` – **paper appendix**: vector figures, LaTeX tables, worked examples, draft captions | `paper/` |

**Instructiveness:** g = gradient of the proxy's NLL on held-out GSM8K *train* reference solutions,
scaled to unit norm. `score[t,v] = g · ∇θ log p(v | prefix_t)`, computed exactly with
`torch.func.jvp`. One SGD step on token v changes the downstream loss by ≈ lr·score, so a
negative score means "teaches". The scripts store `inst = −score`, divided by one global scale
(the median |inst|) in step 5.

## Run

```bash
pip install -r requirements.txt
bash run_all.sh                       # defaults: Qwen2.5-1.5B-Instruct teacher, Qwen2.5-0.5B proxy, 200 problems
TEACHER=Qwen/Qwen2.5-7B-Instruct N=500 bash run_all.sh   # bigger
TEMP=0.7 bash run_all.sh              # sampled traces instead of greedy
```

The teacher and proxy **must share a tokenizer** (e.g. the Qwen2.5 family).

**Rough compute** (one 24 GB GPU, defaults): step 3 is the heaviest, since the 0.5B proxy runs in fp32
with eager attention and the JVP roughly doubles memory. Traces up to ~800 tokens should fit. The 7B teacher (bf16, ~15 GB) needs ≥ 40 GB for steps 1, 2 and 4
at batch size 8; on smaller cards lower `--batch_size`. Reasoning-style teachers (R1-Distill)
write long traces, so raise `--max_new_tokens` to 2048+ and expect step 3 to need more memory. Step 4 costs one generation per tested
position (`bins × per_bin`, default 500).

**Offline:** set `GSM8K_DIR` to a folder containing `train.jsonl` / `test.jsonl` with
`question` and `answer` fields.

## Paper appendix (`runs/paper/`)

| File | Content |
|---|---|
| `fig1_commitment_distribution.pdf` | (a) where tokens commit; (b) teacher confidence by commit layer, i.e. the confound |
| `fig2_instructiveness_vs_depth.pdf` | H1: (a) median + IQR; (b) confidence-controlled, 95% CI |
| `fig3_removal.pdf` | H2: (a) break rate by depth, Wilson 95% CI, n per bin; (b) ROC with AUCs |
| `fig4_mid_disagreement.pdf` | H3: ECDFs, middle layer agrees vs disagrees |
| `fig5_token_example.pdf` | one trace, tokens shaded by commit layer, most instructive outlined |
| `table_stats.tex` | every statistic with a **trace-level cluster bootstrap** 95% CI |
| `examples_removal.tex` / `examples_removal_full.md` | worked removal cases (early → broke, late → fine, counter-example) |
| `examples_tokens.tex` | fig 5 as native LaTeX `\colorbox` tokens |
| `captions.md` | draft captions with this run's numbers filled in |

Figures are sized for NeurIPS text width (5.5 in), use Times-style serif at 7–8 pt, embed
TrueType fonts (`pdf.fonttype 42`), and use a colorblind-validated palette. Include them with
`\includegraphics[width=\textwidth]{...}` (fig 4 at `0.5\textwidth`). The LaTeX snippets need
`booktabs`, `tabularx` and `xcolor`.

**Recommended appendix run:** `N=500 PER_BIN=200 bash run_all.sh` (≈1.5–2 h on one 40 GB GPU).
Pick the fig 5 trace yourself with `--example_id test-123` once you've seen the candidates.

## Reading the results

- `jvp_vs_finite_diff.min_cosine` should be ≈ 1.0. If it isn't, don't trust step 3.
- **H1**: look at `partial_spearman_ctrl_confidence`, not just the raw ρ.
- **H2**: compare `auc_early_commit_predicts_break` with `auc_confidence_predicts_break`, and check
  the depth coefficient in `logit_coef_std`. Depth should stay negative once confidence is included.
- `H1b` asks whether positions that commit late have *some* highly instructive candidate in the
  teacher's top-20, which is what removal actually acts on.

## Caveats

- The logit lens is noisy in early layers. Commitment ("top-1 from layer l onward") is a strict
  definition, but a tuned lens (Belrose et al., 2023) would be a good robustness check.
- Instructiveness is defined relative to *this* proxy and *this* downstream loss.
- Step 4 measures single-token removal with greedy continuation. Removal across many positions
  in a full defended trace can behave differently.
- Smoke-tested end to end on CPU with tiny random models (the pipeline runs and the JVP matches
  finite differences to cosine 1.0000). Not yet run on real models or a GPU.
