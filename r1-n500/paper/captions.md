# Draft captions (numbers filled from this run; edit freely)

**Figure 1.** Where teacher tokens commit. (a) Share of generated tokens by commitment layer, the
earliest layer from which the logit-lens top-1 prediction equals the emitted token at every later
layer. (b) Median teacher probability of the emitted token per commitment layer (band: IQR). Early
commitment goes with high confidence (Spearman -0.19 [-0.19, -0.18]), so the analyses
below also report results controlling for confidence. Layers with fewer than 30 tokens are omitted.

**Figure 2.** Instructiveness against commitment layer. (a) Median and IQR of the exact
(JVP) instructiveness score, in global units (score / median |score|). (b) Mean rank of
instructiveness after regressing out the rank of teacher confidence (band: 95% CI).
Spearman -0.02 [-0.02, -0.01]; partial, controlling for confidence
-0.02 [-0.03, -0.02]. CIs resample whole traces.

**Figure 3.** Removing a single token. (a) Fraction of originally correct answers that become
wrong when the emitted token is banned and the teacher continues, by commitment depth; grey bars
are the control, continuing from the same prefix with the original token under the same sampling
(error bars: Wilson 95% CI). Excess over control, earliest bin
-0.01 [-0.03, 0.01]; latest bin
0.01 [-0.01, 0.02]. (b) ROC for predicting a broken answer.
AUC, early commitment 0.51 [0.31, 0.68]; teacher confidence
0.37 [0.25, 0.49]; instructiveness 0.50 [0.34, 0.70].

**Figure 4.** Instructiveness of tokens where the middle layer's top-1 prediction agrees or
disagrees with the final layer (ECDF, clipped to the 1st–99th percentile). Partial Spearman,
controlling for confidence: -0.02 [-0.02, -0.01].

**Figure 5.** One GSM8K trace (`test-327`), each token shaded by its commitment layer;
orange-outlined tokens are in the top 10% of instructiveness across all
traces.
