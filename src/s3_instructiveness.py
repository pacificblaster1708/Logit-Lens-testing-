"""Step 3: exact per-token instructiveness with a forward-mode derivative (JVP) on a proxy student.

g = grad of the proxy's downstream loss (NLL on held-out GSM8K *train* reference solutions),
scaled to unit norm. For every position t and candidate token v:

    score[t, v] = d/de log p_{theta + e*g}(v | prefix_t)  at e = 0   ( = g . grad log p(v) )

One SGD step on token v changes the downstream loss by about lr * score[t, v],
so a NEGATIVE score means training on v lowers the loss: v is instructive.
We save  instructiveness = -score  (higher = more instructive).

All of it is computed in fp32 with torch.func.jvp, plus an optional finite-difference check.
"""
import argparse

import torch
from torch.func import functional_call, jvp

from common import (build_prompt, load_gsm8k, load_model, load_tokenizer, prompt_style,
                    read_jsonl, reference_solution)


def downstream_grad(proxy, tok, n_ref, device, style):
    """Downstream loss = proxy NLL on held-out reference solutions, written in the teacher's format."""
    refs = load_gsm8k("train", n_ref)
    proxy.zero_grad(set_to_none=True)
    for r in refs:
        p = tok(build_prompt(tok, r["question"], style), add_special_tokens=False)["input_ids"]
        s = tok(reference_solution(r["answer"], style), add_special_tokens=False)["input_ids"]
        ids = torch.tensor([p + s], device=device)
        labels = ids.clone()
        labels[0, :len(p)] = -100
        loss = proxy(ids, labels=labels).loss / len(refs)
        loss.backward()
    g = {k: p.grad.detach().clone() for k, p in proxy.named_parameters() if p.grad is not None}
    norm = torch.sqrt(sum((v.double() ** 2).sum() for v in g.values())).float()
    proxy.zero_grad(set_to_none=True)
    return {k: v / norm for k, v in g.items()}, norm.item()


def logprob_fn(proxy, ids, sl):
    def f(params):
        logits = functional_call(proxy, params, (ids,)).logits
        return torch.log_softmax(logits[0, sl].float(), -1)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--proxy", default="Qwen/Qwen2.5-0.5B",
                    help="must share the teacher's tokenizer")
    ap.add_argument("--teacher", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B",
                    help="tokenizer/prompt format used for the downstream reference set")
    ap.add_argument("--traces", default="runs/traces.jsonl")
    ap.add_argument("--commitment", default="runs/commitment.pt")
    ap.add_argument("--n_ref", type=int, default=64)
    ap.add_argument("--fd_check", type=int, default=2, help="traces to verify with finite differences")
    ap.add_argument("--fd_eps", type=float, default=1e-2)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--out", default="runs/instructiveness.pt")
    a = ap.parse_args()

    tok = load_tokenizer(a.teacher)   # teacher and proxy share token ids; format refs like the teacher
    proxy = load_model(a.proxy, dtype=torch.float32, attn="eager", device=a.device)
    g, gnorm = downstream_grad(proxy, tok, a.n_ref, a.device, prompt_style(a.teacher))
    print(f"downstream grad norm {gnorm:.4g} (direction scaled to unit norm)")

    params = {k: p.detach() for k, p in proxy.named_parameters() if k in g}
    tangents = {k: g[k] for k in params}
    traces = {t["id"]: t for t in read_jsonl(a.traces)}
    commit = torch.load(a.commitment)
    V = proxy.get_output_embeddings().weight.shape[0]

    results = []
    for k, c in enumerate(commit):
        tr = traces[c["id"]]
        ids = torch.tensor([tr["ids"]], device=a.device)
        P = tr["prompt_len"]
        sl = slice(P - 1, ids.shape[1] - 1)
        f = logprob_fn(proxy, ids, sl)
        lp, score = jvp(f, (params,), (tangents,))
        target = c["target"].to(a.device)
        cand = c["topk_ids"].to(a.device)
        assert int(target.max()) < V and int(cand.max()) < V, "teacher/proxy vocab mismatch"
        res = dict(
            id=c["id"],
            inst_target=(-score.gather(-1, target[:, None])[:, 0]).cpu(),
            inst_topk=(-score.gather(-1, cand)).cpu(),
            proxy_logprob_target=lp.gather(-1, target[:, None])[:, 0].cpu(),
        )
        if k < a.fd_check:
            with torch.no_grad():
                plus = f({n: p + a.fd_eps * tangents[n] for n, p in params.items()})
                minus = f({n: p - a.fd_eps * tangents[n] for n, p in params.items()})
            fd = ((plus - minus) / (2 * a.fd_eps)).gather(-1, target[:, None])[:, 0]
            ex = score.gather(-1, target[:, None])[:, 0]
            cos = torch.nn.functional.cosine_similarity(fd, ex, dim=0).item()
            rel = ((fd - ex).norm() / ex.norm().clamp_min(1e-12)).item()
            print(f"[fd check {c['id']}] cosine(JVP, finite diff) = {cos:.5f}, rel. error = {rel:.3e}")
            res["fd_cos"], res["fd_rel"] = cos, rel
        results.append(res)
        del lp, score
        if (k + 1) % 20 == 0:
            print(f"{k + 1}/{len(commit)}", flush=True)
    torch.save(results, a.out)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
