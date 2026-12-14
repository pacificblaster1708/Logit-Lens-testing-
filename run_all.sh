#!/usr/bin/env bash
# Full pipeline. Every setting can be overridden from the environment, e.g.
#   N=500 PER_BIN=200 bash run_all.sh
set -euo pipefail
TEACHER=${TEACHER:-deepseek-ai/DeepSeek-R1-Distill-Qwen-7B}
PROXY=${PROXY:-Qwen/Qwen2.5-0.5B}
N=${N:-200}                 # GSM8K test problems
PER_BIN=${PER_BIN:-100}     # removal tests per commitment-depth bin (5 bins)
TEMPERATURE=${TEMPERATURE:-0.6}          # DeepSeek's recommended setting for R1-Distill; 0 = greedy
MAXTOK=${MAXTOK:-2048}      # max new tokens per answer / continuation
BS=${BS:-8}                 # generation batch size (16 is fine on an 80 GB card)
OUT=${OUT:-runs}
DEVICE=${DEVICE:-cuda}
export PYTORCH_CUDA_ALLOC_CONF=${PYTORCH_CUDA_ALLOC_CONF:-expandable_segments:True}
cd "$(dirname "$0")"
mkdir -p "$OUT"
S=src

# Live results on GitHub: if GITHUB_TOKEN is set, push outputs every PUSH_EVERY seconds
# (default 120) to the 'results' branch, and once more when the run ends or fails.
if [ -n "${GITHUB_TOKEN:-}" ]; then
  export RUN_NAME=${RUN_NAME:-run-$(date -u +%Y%m%d-%H%M)}
  bash tools/autopush.sh "$OUT" &
  PUSH_PID=$!
  trap 'kill $PUSH_PID 2>/dev/null; ONCE=1 bash tools/autopush.sh "$OUT"' EXIT
fi

python $S/s1_generate.py        --teacher "$TEACHER" --n "$N" --temperature "$TEMPERATURE" --max_new_tokens "$MAXTOK" --batch_size "$BS" --device "$DEVICE" --out "$OUT/traces.jsonl"
python $S/s2_commitment.py      --teacher "$TEACHER" --traces "$OUT/traces.jsonl" --device "$DEVICE" --out "$OUT/commitment.pt" --export_dir "$OUT/per_prompt"
python $S/s3_instructiveness.py --proxy "$PROXY" --teacher "$TEACHER" --traces "$OUT/traces.jsonl" --commitment "$OUT/commitment.pt" --device "$DEVICE" --out "$OUT/instructiveness.pt"
python $S/s7_export.py         --teacher "$TEACHER" --traces "$OUT/traces.jsonl" --commitment "$OUT/commitment.pt" --instructiveness "$OUT/instructiveness.pt" --removal "$OUT/removal.jsonl" --export_dir "$OUT/per_prompt"
python $S/s4_removal.py         --teacher "$TEACHER" --traces "$OUT/traces.jsonl" --commitment "$OUT/commitment.pt" --per_bin "$PER_BIN" --temperature "$TEMPERATURE" --max_new_tokens "$MAXTOK" --batch_size "$BS" --device "$DEVICE" --out "$OUT/removal.jsonl"
python $S/s7_export.py         --teacher "$TEACHER" --traces "$OUT/traces.jsonl" --commitment "$OUT/commitment.pt" --instructiveness "$OUT/instructiveness.pt" --removal "$OUT/removal.jsonl" --export_dir "$OUT/per_prompt"
python $S/s5_analyze.py         --commitment "$OUT/commitment.pt" --instructiveness "$OUT/instructiveness.pt" --removal "$OUT/removal.jsonl" --outdir "$OUT/analysis"
python $S/s6_figures.py         --tokenizer "$TEACHER" --commitment "$OUT/commitment.pt" --instructiveness "$OUT/instructiveness.pt" --removal "$OUT/removal.jsonl" --outdir "$OUT/paper"
