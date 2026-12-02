"""LoRA training: 3 rounds x 8 samples x 3 epochs, checkpoints c8/c16/c24."""
import json
import os
import sys
import time

sys.path.insert(0, r"F:\原点学实验\exp06\tools")
import torch
import model_io
from peft import LoraConfig, get_peft_model

ROOT = r"F:\原点学实验\exp06"
ARM = sys.argv[1]
EPOCHS = int(sys.argv[2]) if len(sys.argv) > 2 else 3
PER_ROUND = 8

tok, model = model_io.load()
cfg = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05,
                 target_modules=["q_proj", "k_proj", "v_proj", "o_proj",
                                 "gate_proj", "up_proj", "down_proj"],
                 task_type="CAUSAL_LM")
model = get_peft_model(model, cfg)
model.train()
model.config.use_cache = False
model.gradient_checkpointing_enable()
model.enable_input_require_grads()

data = json.load(open(os.path.join(ROOT, "runs", f"data_{ARM}.json"), encoding="utf-8"))
opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=2e-4)
outdir = os.path.join(ROOT, "adapters", ARM)
os.makedirs(outdir, exist_ok=True)

def encode(prompt, completion):
    text = tok.apply_chat_template([{"role": "user", "content": prompt}],
                                   tokenize=False, add_generation_prompt=True) + completion
    ids = tok(text, return_tensors="pt", truncation=True, max_length=512)
    return ids

steps = 0
for rnd in range(3):
    chunk = data[rnd * PER_ROUND:(rnd + 1) * PER_ROUND]
    t0 = time.time()
    for ep in range(EPOCHS):
        for ex in chunk:
            ids = encode(ex["prompt"], ex["completion"])
            ids = {k: v.to("cuda") for k, v in ids.items()}
            out = model(**ids, labels=ids["input_ids"].clone())
            out.loss.backward()
            opt.step()
            opt.zero_grad(set_to_none=True)
            steps += 1
    ck = os.path.join(outdir, f"c{(rnd + 1) * PER_ROUND}")
    model.save_pretrained(ck)
    peak = torch.cuda.max_memory_allocated() / 1e9
    print(json.dumps({"arm": ARM, "round": rnd + 1, "steps": steps,
                      "loss": round(out.loss.item(), 4), "peak_GB": round(peak, 2),
                      "round_s": round(time.time() - t0, 1), "ckpt": ck}), flush=True)
print("TRAIN_DONE", ARM)

