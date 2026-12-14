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
N=20 PER_BIN=10 bash run_all.sh      # ~10 min check that everything runs
BS=16 bash run_all.sh                 # defaults: DeepSeek-R1-Distill-Qwen-7B teacher, Qwen2.5-0.5B proxy, 200 problems
BS=16 N=500 PER_BIN=200 bash run_all.sh                       # appendix-size run
TEACHER=Qwen/Qwen2.5-7B-Instruct TEMPERATURE=0 MAXTOK=512 bash run_all.sh   # non-reasoning teacher, greedy
```

Settings (environment variables): `TEACHER`, `PROXY`, `N`, `PER_BIN`, `TEMPERATURE`, `MAXTOK`, `BS`, `OUT`, `DEVICE`.
The teacher and proxy **must share token ids** (R1-Distill-Qwen and Qwen2.5 do). Use the same
proxy as your ADS experiments.

**Memory:** one 80 GB GPU is comfortable. The 7B teacher in bf16 is ~15 GB; with 2048-token
answers, step 3 (0.5B proxy in fp32, eager attention, JVP) is the largest at roughly 20–30 GB.
On a 40 GB card use `BS=8`; if step 3 runs out of memory, lower `MAXTOK`.

**Offline:** set `GSM8K_DIR` to a folder containing `train.jsonl` / `test.jsonl` with
`question` and `answer` fields.

## Per-prompt reports (`runs/per_prompt/`)

Written by step 2 as each trace is processed, and rebuilt after steps 3 and 4 with more columns
(`s7_export.py`). For every prompt:

- `<id>.md`: the question and result; how often the middle layer's top-1 matches the final
  layer's (plus layers at ¼ and ¾ depth); the text the model wrote; the text the middle layer
  would have written at each step (teacher-forced); a table of disagreements; and, after step 4,
  that prompt's removal tests.
- `<id>.csv`: one row per token. Columns: token, teacher probability, top-1 at layers
  ¼/½/¾ and final, commitment layer, instructiveness, removal outcome.
- `README.md`: an index of all prompts.

## Live results on GitHub

If `GITHUB_TOKEN` is set, `run_all.sh` starts `tools/autopush.sh` in the background. It pushes
the reports, analysis and figures every `PUSH_EVERY` seconds (default 120) to the **`results`
branch**, in a folder named `RUN_NAME` (default `run-<date>`), and pushes once more when the
run ends or crashes. `STATUS.md` in that folder shows progress. Code on `main` is never touched.
Large binary files (`*.pt`) are not pushed.

```bash
read -s GITHUB_TOKEN && export GITHUB_TOKEN     # paste the token; nothing is shown
RUN_NAME=r1-n500 BS=16 N=500 PER_BIN=200 bash run_all.sh
```

Use a **fine-grained personal access token** limited to this repository, with
**Contents: Read and write**, and a short expiry. The token is passed to git only as a
per-command HTTP header, so it is never saved in `.git/config` or printed.

## R1-Distill specifics (the default teacher)

- **Prompt:** DeepSeek's recommended format, no system prompt, final answer in `\boxed{}`; the
  parser reads the last `\boxed{}` and falls back to the text after `</think>`.
- **Sampling:** T = 0.6, top-p = 0.95 (DeepSeek's recommendation; greedy decoding tends to loop).
  Sampled tokens that were not the teacher's top-1 never "commit" and are excluded from the
  depth analyses.
- **Length:** up to 2048 new tokens. Answers that hit the limit are counted wrong and reported.
- **Removal test with a control:** because continuations are sampled, an answer can break by
  chance. Each test is paired with a control that continues the same prefix with the original
  token under the same sampling. The effect is *break rate − control rate*, shown as grey bars
  in fig 3 and in `table_stats.tex`.
- **Resumable:** step 4 appends after every batch; rerunning it skips finished tests.
- **Downstream loss for the proxy:** GSM8K train references written in the teacher's
  `</think>` … `\boxed{}` format, tokenized with the teacher's tokenizer.

**Runtime on 1× A100 80 GB (`BS=16`), rough:** `N=200 PER_BIN=100` ≈ 2–2.5 h;
`N=500 PER_BIN=200` ≈ 4–6 h. Step 4 dominates (two long continuations per test).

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
