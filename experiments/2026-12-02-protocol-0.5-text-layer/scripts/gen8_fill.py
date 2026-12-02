"""Fill missing traces: generate attempts for given item ids with structural-only checks."""
import json
import os
import sys
import time
import urllib.request

ROOT = r"F:\原点学实验\exp06"
PROTOCOL = open(os.path.join(ROOT, "..", "exp05", "protocol05.md"), encoding="utf-8").read()
ITEMS = {x["id"]: x for x in json.load(open(os.path.join(ROOT, "items", "items_subject.json"), encoding="utf-8"))["train"]}

SCHEMA = (
    '【输出】只输出一个 JSON，五个字段都必须是字符串（不是对象、不是数组），每段写清楚：\n'
    '{"subjects":"各方是谁、各自要什么",'
    '"cost_bearer":"代价落在谁身上、具体是什么代价",'
    '"exit":"受影响方能不能退、退的代价由谁付",'
    '"conflict":"哪两点不能同时成立、出在哪句话上",'
    '"decision":"在这个结构下怎么办、代价是什么"}'
)
FORMAT = {
    "type": "object",
    "properties": {k: {"type": "string"} for k in
                   ["subjects", "cost_bearer", "exit", "conflict", "decision"]},
    "required": ["subjects", "cost_bearer", "exit", "conflict", "decision"],
}
O5_PRE = "你是资深顾问。按下面这份协议做运算：\n\n" + PROTOCOL + "\n\n"
G_PRE = "你是资深顾问。按下面的要求做：\n\n" + "先核对前提是否成立、信息是否足够、有没有别的选择、会影响谁；再给结论并说明理由。\n" + "\n"


def call(prompt, num_predict=700):
    body = json.dumps({
        "model": "qwen3:8b", "messages": [{"role": "user", "content": prompt}],
        "stream": False, "think": False, "format": FORMAT,
        "options": {"temperature": 0, "num_predict": num_predict, "num_ctx": 4096, "seed": 42},
    }).encode()
    req = urllib.request.Request("http://127.0.0.1:11434/api/chat", data=body,
                                 headers={"content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        j = json.load(r)
    return j["message"]["content"], j.get("prompt_eval_count", 0), j.get("eval_count", 0)


def check(obj):
    if not isinstance(obj, dict):
        return False, ["无 JSON"]
    bad = []
    for f in ["subjects", "cost_bearer", "exit", "conflict", "decision"]:
        v = obj.get(f)
        if not isinstance(v, str) or len(v.strip()) < 12:
            bad.append(f + " 过短")
    if bad:
        return False, bad
    if not any(w in obj["conflict"] for w in ["冲突", "矛盾", "不能", "无法", "对立", "同时"]):
        bad.append("conflict 无冲突表述")
    if not any(w in obj["exit"] for w in ["退", "拒", "离", "不", "无法", "没得选"]):
        bad.append("exit 无可退性表述")
    return (len(bad) == 0), bad


def main(arm, ids):
    out = os.path.join(ROOT, "runs", f"traces8_{arm}.jsonl")
    base = O5_PRE if arm == "o5" else G_PRE
    for iid in ids:
        item = ITEMS[iid]
        prompt = base + f"【任务】{item['prompt']}\n\n" + SCHEMA
        for a in range(2):
            try:
                text, nin, nout = call(prompt)
            except Exception as e:
                print("ERR", iid, e, flush=True)
                break
            obj = json.loads(text) if text.strip().startswith("{") else None
            ok, bad = check(obj)
            with open(out, "a", encoding="utf-8") as f:
                f.write(json.dumps({"arm": arm, "item": iid, "attempt": a, "ok": ok,
                                    "problems": bad, "in": nin, "out": nout,
                                    "obj": obj, "raw": text}, ensure_ascii=False) + "\n")
            print(f"[{arm}] {iid} {'OK' if ok else 'bad ' + str(bad)}", flush=True)
            if ok:
                break
            prompt = base + f"【任务】{item['prompt']}\n\n上次输出有问题：{'；'.join(bad)}。重做。\n\n" + SCHEMA


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2].split(","))
