"""Step 4: does removing a token break the answer?

For originally CORRECT traces, sample positions stratified by commitment depth. At each one,
ban the token the teacher actually chose (probability 0), take the teacher's best remaining
token, continue greedily, and check whether the final answer is still correct.
"""
import argparse
import random

import torch

from common import (extract_pred, load_model, load_tokenizer, read_jsonl, same_answer,
                    stop_ids, write_jsonl)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--teacher", default="Qwen/Qwen2.5-7B-Instruct")
    ap.add_argument("--traces", default="runs/traces.jsonl")
    ap.add_argument("--commitment", default="runs/commitment.pt")
    ap.add_argument("--bins", type=int, default=5)
    ap.add_argument("--per_bin", type=int, default=100)
    ap.add_argument("--max_new_tokens", type=int, default=400)
    ap.add_argument("--batch_size", type=int, default=8)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--out", default="runs/removal.jsonl")
    a = ap.parse_args()
    rng = random.Random(a.seed)

    tok = load_tokenizer(a.teacher)
    model = load_model(a.teacher, device=a.device)
    stops = stop_ids(tok)
    traces = {t["id"]: t for t in read_jsonl(a.traces)}

    # candidate positions, bucketed by normalized commitment depth
    buckets = [[] for _ in range(a.bins)]
    for c in torch.load(a.commitment):
        if not c["correct"]:
            continue
        L = c["n_layers"]
        for j in range(len(c["target"])):
            if not c["final_is_top1"][j]:
                continue
            depth = c["commit_layer"][j].item() / L
            b = min(int(depth * a.bins), a.bins - 1)
            buckets[b].append((c["id"], j, depth))
    jobs = []
    for b, items in enumerate(buckets):
        rng.shuffle(items)
        jobs += items[:a.per_bin]
        print(f"depth bin {b}: {len(items)} positions available, testing {min(len(items), a.per_bin)}")

    rows = []
    for s in range(0, len(jobs), a.batch_size):
        batch = jobs[s:s + a.batch_size]
        prefixes = [traces[i]["ids"][:traces[i]["prompt_len"] + j] for i, j, _ in batch]
        chosen = [traces[i]["ids"][traces[i]["prompt_len"] + j] for i, j, _ in batch]
        enc = tok.pad({"input_ids": prefixes}, padding=True, return_tensors="pt").to(a.device)
        with torch.no_grad():
            try:  # only the last position's logits are needed; saves memory on long prefixes
                last = model(**enc, logits_to_keep=1).logits[:, -1].float()
            except TypeError:
                last = model(**enc).logits[:, -1].float()
            last[torch.arange(len(batch)), torch.tensor(chosen)] = float("-inf")
            repl = last.argmax(-1).tolist()
            new = [p + [r] for p, r in zip(prefixes, repl)]
            enc2 = tok.pad({"input_ids": new}, padding=True, return_tensors="pt").to(a.device)
            out = model.generate(**enc2, do_sample=False, max_new_tokens=a.max_new_tokens,
                                 pad_token_id=tok.pad_token_id)
        W = enc2["input_ids"].shape[1]
        for k, (i, j, depth) in enumerate(batch):
            tr = traces[i]
            cont = out[k, W:].tolist()
            cont = cont[:next((q for q, t in enumerate(cont) if t in stops), len(cont))]
            text = tok.decode(tr["ids"][tr["prompt_len"]:tr["prompt_len"] + j] + [repl[k]] + cont,
                              skip_special_tokens=True)
            pred = extract_pred(text)
            P = tr["prompt_len"]
            orig_tail = tr["ids"][P + j:]
            rows.append(dict(id=i, pos=j, depth=depth, removed=tok.decode([chosen[k]]),
                             replacement=tok.decode([repl[k]]), pred=pred, gold=tr["gold"],
                             orig_pred=tr["pred"], broke=not same_answer(pred, tr["gold"]),
                             context=tok.decode(tr["ids"][max(P, P + j - 40):P + j]),
                             orig_continuation=tok.decode(orig_tail, skip_special_tokens=True),
                             new_continuation=tok.decode([repl[k]] + cont, skip_special_tokens=True)))
        print(f"{len(rows)}/{len(jobs)} done, break rate so far "
              f"{sum(r['broke'] for r in rows) / len(rows):.3f}", flush=True)
    write_jsonl(a.out, rows)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
