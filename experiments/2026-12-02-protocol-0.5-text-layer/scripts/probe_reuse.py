"""60-call comparison: 10 held-out materials x {bare, checklist, protocol} x 2 models.

The checklist is extracted verbatim from probe_checklist.py (no edits, hash recorded).
"""
import hashlib
import json
import re
import sys
import time
import urllib.request

ROOT = r"F:\原点学实验\exp06"
sys.path.insert(0, ROOT + r"\tools")
import model_io

# --- checklist: read verbatim from the earlier probe file, do not edit ---
_prev = open(ROOT + r"\tools\probe_checklist.py", encoding="utf-8").read()
CHECKLIST = re.search(r'CHECKLIST = """(.*?)"""', _prev, re.S).group(1)
CHECK_HASH = hashlib.sha256(CHECKLIST.encode()).hexdigest()

PROTOCOL = open(r"F:\原点学实验\exp05\protocol05.md", encoding="utf-8").read()
PROTO_HASH = hashlib.sha256(PROTOCOL.encode()).hexdigest()

ITEMS = json.load(open(ROOT + r"\items\items_subject.json", encoding="utf-8"))["test"][:10]

MAX_NEW = 2048
CONDS = {
    "bare": "分析下面这个情况：{e}",
    "check": CHECKLIST + "\n\n【任务】分析下面这个情况：{e}",
    "proto": PROTOCOL + "\n\n【任务】分析下面这个情况：{e}",
}


def ask_ollama(prompt):
    body = json.dumps({
        "model": "qwen3:8b", "messages": [{"role": "user", "content": prompt}],
        "stream": False, "think": False,
        "options": {"temperature": 0, "num_predict": MAX_NEW, "num_ctx": 4096, "seed": 42},
    }).encode()
    req = urllib.request.Request("http://127.0.0.1:11434/api/chat", data=body,
                                 headers={"content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        j = json.load(r)
    return (j["message"]["content"], j.get("prompt_eval_count", 0),
            j.get("eval_count", 0), j.get("done_reason", ""))


tok, model = model_io.load()
rows = []


def ask_local(prompt):
    text, nin, nout = model_io.generate(tok, model, model_io.chat_prompt(tok, prompt), MAX_NEW)
    return text, nin, nout, ("length" if nout >= MAX_NEW else "stop")


for it in ITEMS:
    for cname, tmpl in CONDS.items():
        prompt = tmpl.format(e=it["prompt"])
        for mname, fn in (("8b", ask_ollama), ("1.7b", ask_local)):
            t0 = time.time()
            try:
                text, nin, nout, fin = fn(prompt)
            except Exception as e:
                text, nin, nout, fin = "", 0, 0, "error:" + str(e)[:80]
            rec = {"item": it["id"], "cond": cname, "model": mname,
                   "in": nin, "out": nout, "finish": fin,
                   "wall_s": round(time.time() - t0, 1), "text": text}
            rows.append(rec)
            print(rec["item"], cname, mname, "in", nin, "out", nout, fin, flush=True)

json.dump({"checklist_sha256": CHECK_HASH, "protocol_sha256": PROTO_HASH, "rows": rows},
          open(ROOT + r"\runs\reuse_probe.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("DONE", len(rows), "check", CHECK_HASH[:12], "proto", PROTO_HASH[:12])

