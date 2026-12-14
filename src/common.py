"""Shared helpers: GSM8K loading, prompts, answer checking, model loading, lens access."""
import json
import re

import torch
from datasets import load_dataset

PROMPT_SUFFIX = {
    "instruct": "\nSolve the problem step by step. End with the line: The answer is <number>.",
    # DeepSeek's recommended prompt for R1-Distill models (no system prompt)
    "r1": "\nPlease reason step by step, and put your final answer within \\boxed{}.",
}


def prompt_style(name):
    return "r1" if "r1" in name.lower() else "instruct"


def load_gsm8k(split, n, offset=0):
    """GSM8K from the Hub; set GSM8K_DIR to a folder with {train,test}.jsonl to load offline."""
    import os
    if os.environ.get("GSM8K_DIR"):
        ds = read_jsonl(os.path.join(os.environ["GSM8K_DIR"], f"{split}.jsonl"))
    else:
        ds = load_dataset("openai/gsm8k", "main", split=split)
    n = min(n, len(ds) - offset)
    return [dict(id=f"{split}-{offset + i}", **ds[offset + i]) for i in range(n)]


def gold_answer(answer_field):
    return answer_field.split("####")[-1].strip().replace(",", "")


def reference_solution(answer_field, style="instruct"):
    """GSM8K reference reasoning rewritten to end in the teacher's answer format."""
    body = answer_field.split("####")[0]
    body = re.sub(r"<<[^>]*>>", "", body).strip()
    g = gold_answer(answer_field)
    if style == "r1":
        return f"{body}\n</think>\n\nThe answer is \\boxed{{{g}}}."
    return f"{body}\nThe answer is {g}."


def build_prompt(tok, question, style=None):
    style = style or prompt_style(tok.name_or_path)
    msgs = [{"role": "user", "content": question + PROMPT_SUFFIX[style]}]
    return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)


_NUM = r"-?\$?\s?[\d,]*\.?\d+"


def _last_boxed(text):
    i = text.rfind("\\boxed{")
    if i < 0:
        return None
    j, depth = i + 7, 1
    while j < len(text) and depth:
        depth += {"{": 1, "}": -1}.get(text[j], 0)
        j += 1
    return text[i + 7:j - 1] if depth == 0 else None


def extract_pred(text):
    b = _last_boxed(text)
    if b is not None:
        b = b.replace("\\!", "").replace("\\,", "").replace("\\$", "")
        m = re.findall(_NUM, b)
        if m:
            return m[-1].replace("$", "").replace(",", "").replace(" ", "").rstrip(".")
    if "</think>" in text:               # answer section only
        text = text.split("</think>")[-1]
    m = re.findall(r"answer is[:\s]*(" + _NUM + ")", text, flags=re.I)
    if not m:
        m = re.findall(_NUM, text)
    if not m:
        return None
    return m[-1].replace("$", "").replace(",", "").replace(" ", "").rstrip(".")


def same_answer(pred, gold):
    if pred is None:
        return False
    try:
        return abs(float(pred) - float(gold)) < 1e-6
    except ValueError:
        return pred.strip() == gold.strip()


def load_model(name, dtype=torch.bfloat16, attn=None, device="cuda"):
    from transformers import AutoModelForCausalLM

    kw = {}
    if attn:
        kw["attn_implementation"] = attn
    try:
        m = AutoModelForCausalLM.from_pretrained(name, dtype=dtype, **kw)
    except TypeError:  # transformers < 4.56
        m = AutoModelForCausalLM.from_pretrained(name, torch_dtype=dtype, **kw)
    return m.to(device).eval()


def load_tokenizer(name, padding_side="left"):
    from transformers import AutoTokenizer

    tok = AutoTokenizer.from_pretrained(name)
    tok.padding_side = padding_side
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    return tok


def final_norm(model):
    """The final normalization applied before the LM head (Llama/Qwen/Mistral/Gemma style)."""
    for path in ("model.norm", "model.final_layernorm", "transformer.ln_f"):
        obj = model
        try:
            for p in path.split("."):
                obj = getattr(obj, p)
            return obj
        except AttributeError:
            continue
    raise ValueError("Could not find the final norm; add its path in final_norm().")


def stop_ids(tok):
    ids = {tok.eos_token_id, tok.pad_token_id}
    for t in ("<|im_end|>", "<|endoftext|>", "<|eot_id|>"):
        i = tok.convert_tokens_to_ids(t)
        if isinstance(i, int) and i != tok.unk_token_id:
            ids.add(i)
    return {i for i in ids if i is not None}


def write_jsonl(path, rows):
    with open(path, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")


def read_jsonl(path):
    with open(path) as f:
        return [json.loads(l) for l in f]
