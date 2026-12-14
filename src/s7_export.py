"""Step 7: rebuild the per-prompt reports with everything available so far
(adds instructiveness after step 3 and removal-test results after step 4)."""
import argparse
import os
from collections import defaultdict

import torch

from common import load_tokenizer, read_jsonl
from export import write_index, write_prompt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--teacher", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
    ap.add_argument("--traces", default="runs/traces.jsonl")
    ap.add_argument("--commitment", default="runs/commitment.pt")
    ap.add_argument("--instructiveness", default="runs/instructiveness.pt")
    ap.add_argument("--removal", default="runs/removal.jsonl")
    ap.add_argument("--export_dir", default="runs/per_prompt")
    a = ap.parse_args()

    tok = load_tokenizer(a.teacher)
    traces = {t["id"]: t for t in read_jsonl(a.traces)}
    inst = {}
    if os.path.exists(a.instructiveness):
        scores = torch.load(a.instructiveness)
        all_v = torch.cat([r["inst_target"] for r in scores])
        scale = all_v.abs().median().item() or 1.0          # same global units as the figures
        inst = {r["id"]: r["inst_target"] / scale for r in scores}
    rem = defaultdict(dict)
    if os.path.exists(a.removal):
        for r in read_jsonl(a.removal):
            rem[r["id"]][r["pos"]] = r
    for c in torch.load(a.commitment):
        write_prompt(a.export_dir, traces[c["id"]], c, tok, inst.get(c["id"]), rem.get(c["id"]))
    write_index(a.export_dir)
    print("wrote", a.export_dir)


if __name__ == "__main__":
    main()
