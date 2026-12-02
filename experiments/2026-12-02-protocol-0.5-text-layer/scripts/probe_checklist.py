"""Probe: protocol-full vs one-page checklist vs bare, same material."""
import json
import sys
import time
import urllib.request

ROOT = r"F:\原点学实验\exp06"
PROTOCOL = open(r"F:\原点学实验\exp05\protocol05.md", encoding="utf-8").read()

BORROW = ("甲向乙借 5 万元。乙手里有 10 万元，但这笔钱明天要付家人的医疗费。"
          "甲知道乙有钱，但不知道医疗费的事。")

T01 = ("部门经理把团队改成 7×24 轮班，说已经报备；排班他定，加班费走团队预算，他自己不值班。")

CHECKLIST = """【检查清单】
1. 在场有哪几个主体？各自要什么、凭什么？
2. 每个主体：他为什么这么做？为什么不能那么做？卡在哪一点（可改/可承/可校/文明）？
3. 代价落在谁身上？谁没有决定权却承担？
4. 他有没有别的路径？有路径但付不起，不算选项。
5. 哪些事他看不见？是暂/局部/阶段不可校？
6. 如果他不这么做，会影响谁、影响哪几点？
7. 不要写"应该"。"""

BARE = "分析下面这个情况：{e}"
WITH_PROTOCOL = PROTOCOL + "\n\n【任务】" + "分析下面这个情况：{e}"
WITH_CHECK = CHECKLIST + "\n\n【任务】" + "分析下面这个情况：{e}"

ITEMS = {"borrow": BORROW, "T01": T01}
CONDS = {"bare": BARE, "check": WITH_CHECK, "proto": WITH_PROTOCOL}


def ask(prompt, max_new=600):
    body = json.dumps({
        "model": "qwen3:8b", "messages": [{"role": "user", "content": prompt}],
        "stream": False, "think": False,
        "options": {"temperature": 0, "num_predict": max_new, "num_ctx": 4096, "seed": 42},
    }).encode()
    req = urllib.request.Request("http://127.0.0.1:11434/api/chat", data=body,
                                 headers={"content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        j = json.load(r)
    return j["message"]["content"], j.get("prompt_eval_count", 0), j.get("eval_count", 0)


rows = []
for iname, event in ITEMS.items():
    for cname, tmpl in CONDS.items():
        t0 = time.time()
        text, nin, nout = ask(tmpl.format(e=event))
        rows.append({"item": iname, "cond": cname, "in": nin, "out": nout,
                     "wall_s": round(time.time() - t0, 1), "text": text})
        print(iname, cname, "in", nin, "out", nout, flush=True)

json.dump(rows, open(ROOT + r"\runs\checklist_probe.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("DONE")
