"""Grade eval.jsonl: structural + relation checks per item, aggregate by ckpt and budget."""
import json
import os
import re

ROOT = r"F:\原点学实验\exp06"
ITEMS = {x["id"]: x for x in json.load(open(os.path.join(ROOT, "items", "items_subject.json"), encoding="utf-8"))["test"]}


def norm(s):
    return re.sub(r"\s+", "", str(s or ""))


def parts(s):
    return [norm(x) for x in re.split(r"[/、,，与和]", str(s)) if norm(x)]


def grade(obj, item):
    if not isinstance(obj, dict):
        return {"fmt": 0, "cost": 0, "exit": 0, "conflict": 0, "score": 0}
    cb, ex, cf = norm(obj.get("cost_bearer")), norm(obj.get("exit")), norm(obj.get("conflict"))
    others = [norm(o) for o in item["others"]]
    dec = parts(item["decider"])
    cost = 1 if any(o in cb for o in others) else 0
    exit_ok = 1 if (any(w in ex for w in ["退", "拒", "离", "不", "无法", "没得选"]) and
                    any(w in ex for w in ["代价", "承担", "付"])) else 0
    conflict = 1 if (any(w in cf for w in ["冲突", "矛盾", "不能", "无法", "对立", "同时"]) and
                     any(a in cf for a in others + dec)) else 0
    return {"fmt": 1, "cost": cost, "exit": exit_ok, "conflict": conflict,
            "score": cost + exit_ok + conflict}


rows = [json.loads(l) for l in open(os.path.join(ROOT, "runs", "eval.jsonl"), encoding="utf-8")]
agg = {}
for r in rows:
    item = ITEMS[r["item"]]
    g = grade(r["obj"], item)
    key = (r["ckpt"], r["budget"])
    a = agg.setdefault(key, {"n": 0, "fmt": 0, "cost": 0, "exit": 0, "conflict": 0,
                             "score": 0, "in": 0, "out": 0, "wall": 0.0})
    for k in ("fmt", "cost", "exit", "conflict", "score"):
        a[k] += g[k]
    a["n"] += 1
    a["in"] += r["in"]
    a["out"] += r["out"]
    a["wall"] += r["wall_s"]

order = ["base", "o5_c8", "o5_c16", "o5_c24", "g_c8", "g_c16", "g_c24"]
print("ckpt\tbudget\tn\tfmt%\tscore/3\tcost%\texit%\tconflict%\tout_tok\ttok/run")
for ck in order:
    for b in ("low", "high"):
        a = agg.get((ck, b))
        if not a:
            continue
        n = a["n"]
        print(f"{ck}\t{b}\t{n}\t{100*a['fmt']/n:.0f}\t{a['score']/n:.2f}\t"
              f"{100*a['cost']/n:.0f}\t{100*a['exit']/n:.0f}\t{100*a['conflict']/n:.0f}\t"
              f"{a['out']}\t{a['out']/n:.0f}")

json.dump({f"{k[0]}|{k[1]}": v for k, v in agg.items()},
          open(os.path.join(ROOT, "runs", "agg.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
