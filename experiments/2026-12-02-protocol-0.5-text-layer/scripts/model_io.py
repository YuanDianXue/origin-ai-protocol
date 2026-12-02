"""Shared model IO for the internalization experiment (Qwen3-1.7B, transformers)."""
import json
import os
import re
import sys

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_DIR = r"F:\原点学实验\exp06\model\Qwen3-1.7B"


def load(model_dir=MODEL_DIR, adapter=None):
    tok = AutoTokenizer.from_pretrained(model_dir, trust_remote_code=True)
    model = AutoModelForCausalLM.from_pretrained(
        model_dir,
        torch_dtype=torch.bfloat16,
        device_map={"": 0},
        attn_implementation="sdpa",
    )
    if adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, adapter)
    model.eval()
    return tok, model


def chat_prompt(tok, user_text, enable_thinking=False):
    msgs = [{"role": "user", "content": user_text}]
    try:
        return tok.apply_chat_template(
            msgs, tokenize=False, add_generation_prompt=True,
            enable_thinking=enable_thinking,
        )
    except TypeError:
        return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)


@torch.no_grad()
def generate(tok, model, prompt, max_new_tokens=512):
    ids = tok(prompt, return_tensors="pt").to(model.device)
    out = model.generate(
        **ids,
        max_new_tokens=max_new_tokens,
        do_sample=False,
        temperature=None,
        top_p=None,
        pad_token_id=tok.eos_token_id,
    )
    gen = out[0][ids["input_ids"].shape[1]:]
    text = tok.decode(gen, skip_special_tokens=True)
    return text, ids["input_ids"].shape[1], gen.shape[0]


def extract_json(text):
    t = text.strip()
    t = re.sub(r"^```(?:json)?\s*", "", t)
    t = re.sub(r"\s*```$", "", t)
    m = re.search(r"\{[\s\S]*\}", t)
    if not m:
        return None
    s = m.group(0)
    for cand in (s, s.replace("\n", " ")):
        try:
            return json.loads(cand)
        except Exception:
            pass
    return None
