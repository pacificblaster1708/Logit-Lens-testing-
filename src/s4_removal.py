"""Step 4: does removing a token break the answer?

For originally CORRECT traces, sample positions stratified by commitment depth. At each one,
ban the token the teacher actually chose (probability 0), draw a replacement from the
renormalised remaining distribution, let the teacher finish, and check the final answer.

With sampling (temperature > 0, the default for R1-Distill) an answer can also go wrong by
chance, so every test has a CONTROL: the same prefix continued with the ORIGINAL token and the
same sampling settings. The effect of removal is  broke - broke_control.
With --temperature 0 everything is greedy and the control is skipped.

Results are appended after every batch, so an interrupted run resumes where it stopped.
"""
import json
import os
import argparse
import random

import torch

from common import extract_pred, load_model, load_tokenizer, read_jsonl, same_answer, stop_ids


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--teacher", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
    ap.add_argument("--traces", default="runs/traces.jsonl")
    ap.add_argument("--commitment", default="runs/commitment.pt")
    ap.add_argument("--bins", type=int, default=5)
    ap.add_argument("--per_bin", type=int, default=100)
    ap.add_argument("--max_new_tokens", type=int, default=2048)
    ap.add_argument("--temperature", type=float, default=0.6, help="0 = greedy, no control")
    ap.add_argument("--top_p", type=float, default=0.95)
    ap.add_argument("--batch_size", type=int, default=8)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--out", default="runs/removal.jsonl")
    a = ap.parse_args()
    rng = random.Random(a.seed)
    torch.manual_seed(a.seed)
    sample = a.temperature > 0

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
    if os.path.exists(a.out):                          # resume
        rows = [json.loads(l) for l in open(a.out)]
        done = {(r["id"], r["pos"]) for r in rows}
        jobs = [x for x in jobs if (x[0], x[1]) not in done]
        print(f"resuming: {len(rows)} done, {len(jobs)} left")

    def finish(prefix_plus, k, out, W):
        cont = out[k, W:].tolist()
        cut = next((q for q, t in enumerate(cont) if t in stops), None)
        return (cont[:cut] if cut is not None else cont), cut is None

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
            if sample:   # draw the replacement from the renormalised nucleus, as the defense would
                pr = torch.softmax(last / a.temperature, -1)
                sp, si = pr.sort(-1, descending=True)
                sp[(sp.cumsum(-1) - sp) > a.top_p] = 0
                repl = si.gather(-1, torch.multinomial(sp / sp.sum(-1, keepdim=True), 1))[:, 0].tolist()
            else:
                repl = last.argmax(-1).tolist()
            seqs = [p + [r] for p, r in zip(prefixes, repl)]
            if sample:   # control: same prefix, ORIGINAL token, same sampling
                seqs += [p + [c] for p, c in zip(prefixes, chosen)]
            enc2 = tok.pad({"input_ids": seqs}, padding=True, return_tensors="pt").to(a.device)
            gen_kw = dict(do_sample=True, temperature=a.temperature, top_p=a.top_p) if sample \
                else dict(do_sample=False)
            out = model.generate(**enc2, max_new_tokens=a.max_new_tokens,
                                 pad_token_id=tok.pad_token_id, **gen_kw)
        W = enc2["input_ids"].shape[1]
        new_rows = []
        for k, (i, j, depth) in enumerate(batch):
            tr = traces[i]
            P = tr["prompt_len"]
            head = tr["ids"][P:P + j]
            cont, trunc = finish(None, k, out, W)
            pred = extract_pred(tok.decode(head + [repl[k]] + cont, skip_special_tokens=True))
            row = dict(id=i, pos=j, depth=depth, removed=tok.decode([chosen[k]]),
                       replacement=tok.decode([repl[k]]), pred=pred, gold=tr["gold"],
                       orig_pred=tr["pred"], broke=not same_answer(pred, tr["gold"]),
                       truncated=trunc,
                       context=tok.decode(tr["ids"][max(P, P + j - 40):P + j]),
                       orig_continuation=tok.decode(tr["ids"][P + j:], skip_special_tokens=True),
                       new_continuation=tok.decode([repl[k]] + cont, skip_special_tokens=True))
            if sample:
                ccont, ctrunc = finish(None, k + len(batch), out, W)
                cpred = extract_pred(tok.decode(head + [chosen[k]] + ccont, skip_special_tokens=True))
                row.update(pred_control=cpred, broke_control=not same_answer(cpred, tr["gold"]),
                           truncated_control=ctrunc)
            new_rows.append(row)
        rows += new_rows
        with open(a.out, "a") as f:
            for r in new_rows:
                f.write(json.dumps(r) + "\n")
        msg = f"{len(rows)} done, break rate {sum(r['broke'] for r in rows) / len(rows):.3f}"
        if sample:
            msg += f", control {sum(r['broke_control'] for r in rows) / len(rows):.3f}"
        print(msg, flush=True)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
