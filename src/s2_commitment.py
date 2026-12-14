"""Step 2: logit-lens commitment depth for every generated token of every trace.

For a generated token y_t, layer l "predicts" it if argmax(lm_head(norm(h_l))) == y_t.
commit_layer = the earliest layer l such that every layer from l to the last predicts y_t.
If the final layer itself does not rank y_t first (possible when traces were sampled),
the token never commits and commit_layer = L + 1.

Also records the middle-vs-final disagreement (idea 2): does layer m's top token
differ from the final top token?
"""
import argparse

import torch

from common import final_norm, load_model, load_tokenizer, read_jsonl
from export import write_index, write_prompt


@torch.no_grad()
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--teacher", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
    ap.add_argument("--traces", default="runs/traces.jsonl")
    ap.add_argument("--mid_layer", type=int, default=-1, help="-1 = L // 2")
    ap.add_argument("--topk", type=int, default=20)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--out", default="runs/commitment.pt")
    ap.add_argument("--export_dir", default="runs/per_prompt",
                    help="per-prompt reports (middle vs final layer); empty string to skip")
    a = ap.parse_args()

    tok = load_tokenizer(a.teacher)
    model = load_model(a.teacher, device=a.device)
    norm, head = final_norm(model), model.get_output_embeddings()
    traces = read_jsonl(a.traces)
    results = []
    for k, tr in enumerate(traces):
        ids = torch.tensor([tr["ids"]], device=a.device)
        P = tr["prompt_len"]
        if ids.shape[1] <= P:
            continue
        out = model(ids, output_hidden_states=True)
        hs = out.hidden_states  # (embeddings, layer 1, ..., layer L)
        L = len(hs) - 1
        mid = a.mid_layer if a.mid_layer > 0 else L // 2
        lens_layers = sorted({max(1, L // 4), mid, (3 * L) // 4})   # layers kept for the reports
        target = ids[0, P:]                      # tokens y_t
        sl = slice(P - 1, ids.shape[1] - 1)      # positions whose logits predict y_t

        final_logits = out.logits[0, sl].float()
        final_lp = torch.log_softmax(final_logits, -1)
        final_top1 = final_logits.argmax(-1)
        match = torch.zeros(L, target.numel(), dtype=torch.bool, device=a.device)
        mid_top1, lens_top1 = None, {}
        for l in range(1, L):
            z = head(norm(hs[l][0, sl]))
            top1 = z.argmax(-1)
            match[l - 1] = top1 == target
            if l == mid:
                mid_top1 = top1
            if l in lens_layers:
                lens_top1[l] = top1.cpu()
        match[L - 1] = final_top1 == target

        # earliest l such that match[l:] is all True
        suffix_all = torch.flip(torch.cumprod(torch.flip(match.int(), [0]), 0), [0]).bool()
        any_commit = suffix_all.any(0)
        first = suffix_all.int().argmax(0) + 1   # 1-based layer index
        commit = torch.where(any_commit, first, torch.full_like(first, L + 1))

        topv, topi = final_lp.topk(a.topk, -1)
        results.append(dict(
            id=tr["id"], correct=tr["correct"], prompt_len=P, n_layers=L, mid_layer=mid,
            target=target.cpu(),
            commit_layer=commit.cpu(),
            final_is_top1=(final_top1 == target).cpu(),
            final_logprob=final_lp.gather(-1, target[:, None])[:, 0].cpu(),
            entropy=-(final_lp.exp() * final_lp).sum(-1).cpu(),
            mid_disagree=(mid_top1 != final_top1).cpu(),
            topk_ids=topi.cpu(), topk_logprobs=topv.cpu(),
            lens_layers=lens_layers, lens_top1=torch.stack([lens_top1[l] for l in lens_layers]),
        ))
        if a.export_dir:
            write_prompt(a.export_dir, tr, results[-1], tok)
            if (k + 1) % 10 == 0:
                write_index(a.export_dir)
        if (k + 1) % 20 == 0:
            print(f"{k + 1}/{len(traces)}", flush=True)
    if a.export_dir:
        write_index(a.export_dir)
    torch.save(results, a.out)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
