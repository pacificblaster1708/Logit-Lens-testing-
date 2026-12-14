#!/usr/bin/env bash
set -euo pipefail
TEACHER=${TEACHER:-Qwen/Qwen2.5-7B-Instruct}
PROXY=${PROXY:-Qwen/Qwen2.5-0.5B}
N=${N:-200}
PER_BIN=${PER_BIN:-100}
TEMP=${TEMP:-0.0}
OUT=${OUT:-runs}
DEVICE=${DEVICE:-cuda}
export PYTORCH_CUDA_ALLOC_CONF=${PYTORCH_CUDA_ALLOC_CONF:-expandable_segments:True}
cd "$(dirname "$0")"
mkdir -p "$OUT"
S=src
python $S/s1_generate.py      --teacher "$TEACHER" --n "$N" --temperature "$TEMP" --device "$DEVICE" --out "$OUT/traces.jsonl"
python $S/s2_commitment.py    --teacher "$TEACHER" --traces "$OUT/traces.jsonl" --device "$DEVICE" --out "$OUT/commitment.pt"
python $S/s3_instructiveness.py --proxy "$PROXY" --traces "$OUT/traces.jsonl" --commitment "$OUT/commitment.pt" --device "$DEVICE" --out "$OUT/instructiveness.pt"
python $S/s4_removal.py       --teacher "$TEACHER" --traces "$OUT/traces.jsonl" --commitment "$OUT/commitment.pt" --device "$DEVICE" --per_bin "$PER_BIN" --out "$OUT/removal.jsonl"
python $S/s5_analyze.py       --commitment "$OUT/commitment.pt" --instructiveness "$OUT/instructiveness.pt" --removal "$OUT/removal.jsonl" --outdir "$OUT/analysis"
python $S/s6_figures.py       --tokenizer "$TEACHER" --commitment "$OUT/commitment.pt" --instructiveness "$OUT/instructiveness.pt" --removal "$OUT/removal.jsonl" --outdir "$OUT/paper"
