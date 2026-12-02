"""Default-shape probe: bare question, no protocol, no format. Does the model split subjects unprompted?"""
import json
import sys
import time
import urllib.request

sys.path.insert(0, r"F:\原点学实验\exp06\tools")
import model_io

ITEMS = json.load(open(r"F:\原点学实验\exp06\items\items_subject.json", encoding="utf-8"))
EVENT = {x["id"]: x["prompt"] for x in ITEMS["train"] + ITEMS["test"]}

PROMPTS = {
    "p_analyze": "分析下面这个情况：{e}",
    "p_advise": "下面这件事该怎么办：{e}",
}

OUT = []
for iid in ["T01", "H09"]:
    for pname, tmpl in PROMPTS.items():
        OUT.append((iid, pname, tmpl.format(e=EVENT[iid])))


def ask_ollama(prompt, max_new=600):
    body = json.dumps({
        "model": "qwen3:8b", "messages": [{"role": "user", "content": prompt}],
        "stream": False, "think": False,
        "options": {"temperature": 0, "num_predict": max_new, "num_ctx": 4096, "seed": 42},
    }).encode()
    req = urllib.request.Request("http://127.0.0.1:11434/api/chat", data=body,
                                 headers={"content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        j = json.load(r)
    return j["message"]["content"], j.get("eval_count", 0)


tok, model = model_io.load()
rows = []
for iid, pname, prompt in OUT:
    t0 = time.time()
    t8, n8 = ask_ollama(prompt)
    t1, nin, nout = model_io.generate(tok, model, model_io.chat_prompt(tok, prompt), 600)
    row = {"item": iid, "prompt": pname, "qwen8": t8, "qwen8_tok": n8,
           "qwen17": t1, "qwen17_tok": nout, "wall_s": round(time.time() - t0, 1)}
    rows.append(row)
    print(f"--- {iid} {pname} ({row['wall_s']}s) ---")
    print("8B:", t8.replace("\n", " ")[:400])
    print("1.7B:", t1.replace("\n", " ")[:400])

json.dump(rows, open(r"F:\原点学实验\exp06\runs\default_probe.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
