"""Step 1: generate teacher reasoning traces on GSM8K test problems."""
import argparse

import torch

from common import (build_prompt, extract_pred, gold_answer, load_gsm8k, load_model,
                    load_tokenizer, same_answer, stop_ids, write_jsonl)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--teacher", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--temperature", type=float, default=0.6,
                    help="0 = greedy. DeepSeek recommends 0.6 for R1-Distill; greedy tends to loop")
    ap.add_argument("--top_p", type=float, default=0.95)
    ap.add_argument("--max_new_tokens", type=int, default=2048)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--batch_size", type=int, default=8)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--out", default="runs/traces.jsonl")
    a = ap.parse_args()

    torch.manual_seed(a.seed)
    tok = load_tokenizer(a.teacher)
    model = load_model(a.teacher, device=a.device)
    stops = stop_ids(tok)
    probs = load_gsm8k("test", a.n)

    rows = []
    for b in range(0, len(probs), a.batch_size):
        batch = probs[b:b + a.batch_size]
        prompts = [build_prompt(tok, p["question"]) for p in batch]
        enc = tok(prompts, return_tensors="pt", padding=True, add_special_tokens=False).to(a.device)
        gen_kw = dict(max_new_tokens=a.max_new_tokens, pad_token_id=tok.pad_token_id)
        if a.temperature > 0:
            gen_kw.update(do_sample=True, temperature=a.temperature, top_p=a.top_p)
        else:
            gen_kw.update(do_sample=False)
        with torch.no_grad():
            out = model.generate(**enc, **gen_kw)
        P = enc["input_ids"].shape[1]
        for i, p in enumerate(batch):
            prompt_ids = enc["input_ids"][i][enc["attention_mask"][i].bool()].tolist()
            gen = out[i, P:].tolist()
            cut = next((j for j, t in enumerate(gen) if t in stops), None)
            truncated = cut is None
            gen = gen[:cut] if cut is not None else gen
            text = tok.decode(gen, skip_special_tokens=True)
            gold = gold_answer(p["answer"])
            pred = extract_pred(text)
            rows.append(dict(id=p["id"], question=p["question"], gold=gold, pred=pred,
                             correct=same_answer(pred, gold) and not truncated, truncated=truncated,
                             prompt_len=len(prompt_ids),
                             ids=prompt_ids + gen, text=text))
        acc = sum(r["correct"] for r in rows) / len(rows)
        tr = sum(r["truncated"] for r in rows)
        print(f"{len(rows)}/{len(probs)} traces, teacher accuracy {acc:.3f}, "
              f"hit the token limit {tr} (counted wrong)", flush=True)

    write_jsonl(a.out, rows)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
