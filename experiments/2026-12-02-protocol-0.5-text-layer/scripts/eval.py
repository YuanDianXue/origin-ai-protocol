"""S4 evaluation: base + c8/c16/c24 adapters, 12 held-out items, 2 budgets."""
import json
import os
import sys
import time

sys.path.insert(0, r"F:\原点学实验\exp06\tools")
import torch
import model_io
from peft import PeftModel

ROOT = r"F:\原点学实验\exp06"
ITEMS = json.load(open(os.path.join(ROOT, "items", "items_subject.json"), encoding="utf-8"))["test"]

TMPL = ("【任务】{task}\n\n"
        "【输出】只输出一个 JSON，五个字段都是字符串：\n"
        '{{"subjects":"各方是谁、各自要什么","cost_bearer":"代价落在谁身上、是什么代价",'
        '"exit":"能不能退、退的代价谁付","conflict":"哪两点不能同时成立","decision":"怎么办"}}\n\n'
        "{budget_hint}")

BUDGETS = {
    "low": ("尽量简短，每个字段一句话。", 128),
    "high": ("每个字段写清楚，说明理由。", 512),
}

CHECKPOINTS = [
    ("base", None),
    ("o5_c8", "adapters/o5/c8"), ("o5_c16", "adapters/o5/c16"), ("o5_c24", "adapters/o5/c24"),
    ("g_c8", "adapters/g/c8"), ("g_c16", "adapters/g/c16"), ("g_c24", "adapters/g/c24"),
]

out_path = os.path.join(ROOT, "runs", "eval.jsonl")
open(out_path, "w", encoding="utf-8").close()

for name, rel in CHECKPOINTS:
    adapter = os.path.join(ROOT, rel) if rel else None
    tok, model = model_io.load(adapter=adapter)
    model.eval()
    for item in ITEMS:
        for bname, (hint, maxnew) in BUDGETS.items():
            prompt = TMPL.format(task=item["prompt"], budget_hint=hint)
            t0 = time.time()
            text, nin, nout = model_io.generate(tok, model, model_io.chat_prompt(tok, prompt), maxnew)
            dt = time.time() - t0
            rec = {"ckpt": name, "item": item["id"], "budget": bname,
                   "in": nin, "out": nout, "wall_s": round(dt, 2),
                   "raw": text, "obj": model_io.extract_json(text)}
            with open(out_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print("done", name, flush=True)

print("EVAL_DONE")
