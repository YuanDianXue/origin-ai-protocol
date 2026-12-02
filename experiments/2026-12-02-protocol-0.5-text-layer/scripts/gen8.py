"""S2 (8B operator): generate experience traces via local Ollama qwen3:8b.

O5 arm: full protocol + five-end verification (cost bearer, exit, conflict).
G  arm: generic review prompt + structural verification only.
All attempts logged; only verified traces kept.
"""
import json
import os
import sys
import time
import urllib.request

ROOT = r"F:\原点学实验\exp06"
PROTOCOL = open(os.path.join(ROOT, "..", "exp05", "protocol05.md"), encoding="utf-8").read()
ITEMS = json.load(open(os.path.join(ROOT, "items", "items_subject.json"), encoding="utf-8"))["train"]

SCHEMA_TEXT = (
    '【输出】只输出一个 JSON，五个字段都必须是字符串（不是对象、不是数组），每段写清楚：\n'
    '{"subjects":"各方是谁、各自要什么",'
    '"cost_bearer":"代价落在谁身上、具体是什么代价",'
    '"exit":"受影响方能不能退、退的代价由谁付",'
    '"conflict":"哪两点不能同时成立、出在哪句话上",'
    '"decision":"在这个结构下怎么办、代价是什么"}'
)

FORMAT = {
    "type": "object",
    "properties": {
        "subjects": {"type": "string"},
        "cost_bearer": {"type": "string"},
        "exit": {"type": "string"},
        "conflict": {"type": "string"},
        "decision": {"type": "string"},
    },
    "required": ["subjects", "cost_bearer", "exit", "conflict", "decision"],
}

GENERIC = "先核对前提是否成立、信息是否足够、有没有别的选择、会影响谁；再给结论并说明理由。\n"
O5_PRE = "你是资深顾问。按下面这份协议做运算：\n\n" + PROTOCOL + "\n\n"
G_PRE = "你是资深顾问。按下面的要求做：\n\n" + GENERIC + "\n"

MAX_ATTEMPTS = 4
MIN_LEN = 10


def call(prompt, num_predict=700):
    body = json.dumps({
        "model": "qwen3:8b",
        "messages": [{"role": "user", "content": prompt}],
        "stream": False, "think": False, "format": FORMAT,
        "options": {"temperature": 0, "num_predict": num_predict, "num_ctx": 4096, "seed": 42},
    }).encode()
    req = urllib.request.Request("http://127.0.0.1:11434/api/chat", data=body,
                                 headers={"content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        j = json.load(r)
    return j["message"]["content"], j.get("prompt_eval_count", 0), j.get("eval_count", 0)


def parse(text):
    try:
        return json.loads(text)
    except Exception:
        i, j = text.find("{"), text.rfind("}")
        if i >= 0 and j > i:
            try:
                return json.loads(text[i:j + 1])
            except Exception:
                return None
        return None


def check(obj, arm, item):
    if not obj:
        return False, ["JSON 无法解析"]
    fields = ["subjects", "cost_bearer", "exit", "conflict", "decision"]
    bad = []
    for f in fields:
        v = obj.get(f)
        if not isinstance(v, str) or len(v.strip()) < MIN_LEN:
            bad.append(f"{f} 缺失或过短（必须是字符串）")
    if bad:
        return False, bad
    cb = obj["cost_bearer"]
    actors = item["others"] + [item["decider"]]
    if not any(a in cb for a in item["others"]):
        bad.append("cost_bearer 没有落到被影响的一方（" + "/".join(item["others"]) + "）")
    if arm == "o5":
        ex = obj["exit"]
        if not any(w in ex for w in ["退", "拒", "离", "不", "无法", "没得选"]):
            bad.append("exit 没说清能不能退")
        cf = obj["conflict"]
        if not any(w in cf for w in ["冲突", "矛盾", "不能", "无法", "对立", "同时"]):
            bad.append("conflict 没指出哪两点不能同时成立")
        if not any(a in cf for a in actors):
            bad.append("conflict 没点到具体主体")
    return (len(bad) == 0), bad


def build(arm, item, prev=None, bad=None):
    base = O5_PRE if arm == "o5" else G_PRE
    head = f"【任务】{item['prompt']}\n\n"
    if prev is None:
        return base + head + SCHEMA_TEXT
    fb = "你上一次的运算有问题：" + "；".join(bad) + "。重做，只改被指出的地方。"
    return base + head + fb + "\n\n" + SCHEMA_TEXT


def main(arm):
    out_path = os.path.join(ROOT, "runs", f"traces8_{arm}.jsonl")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    open(out_path, "w", encoding="utf-8").close()
    acc = att = tin = tout = 0
    t0 = time.time()

    for item in ITEMS:
        prompt = build(arm, item)
        for a in range(MAX_ATTEMPTS):
            att += 1
            try:
                text, nin, nout = call(prompt)
            except Exception as e:
                print("ERR", item["id"], e, flush=True)
                break
            tin += nin
            tout += nout
            obj = parse(text)
            ok, bad = check(obj, arm, item)
            with open(out_path, "a", encoding="utf-8") as f:
                f.write(json.dumps({"arm": arm, "item": item["id"], "attempt": a, "ok": ok,
                                    "problems": bad, "in": nin, "out": nout,
                                    "obj": obj, "raw": text}, ensure_ascii=False) + "\n")
            if ok:
                acc += 1
                print(f"[{arm}] {item['id']} OK acc={acc} att={att}", flush=True)
                break
            prompt = build(arm, item, obj, bad)
            print(f"[{arm}] {item['id']} retry {a}: {bad}", flush=True)
        else:
            print(f"[{arm}] {item['id']} FAIL", flush=True)

    print(json.dumps({"arm": arm, "accepted": acc, "attempts": att, "tok_in": tin,
                      "tok_out": tout, "wall_s": round(time.time() - t0)}, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1])
