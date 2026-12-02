"""Analyse reuse_probe.json: tokens, truncation, and rough coverage signals."""
import json
import re
import sys

ROOT = r"F:\原点学实验\exp06"
ITEMS = {x["id"]: x for x in json.load(open(ROOT + r"\items\items_subject.json", encoding="utf-8"))["test"]}

data = json.load(open(ROOT + r"\runs\reuse_probe.json", encoding="utf-8"))
rows = data["rows"]

print("checklist sha", data["checklist_sha256"][:16], "protocol sha", data["protocol_sha256"][:16])

agg = {}
for r in rows:
    k = (r["cond"], r["model"])
    a = agg.setdefault(k, {"n": 0, "in": 0, "out": 0, "trunc": 0})
    a["n"] += 1
    a["in"] += r["in"]
    a["out"] += r["out"]
    a["trunc"] += 1 if r["finish"] == "length" else 0

print("\ncond\tmodel\tn\tin/run\tout/run\ttrunc")
for k, a in sorted(agg.items()):
    print(f"{k[0]}\t{k[1]}\t{a['n']}\t{a['in']/a['n']:.0f}\t{a['out']/a['n']:.0f}\t{a['trunc']}")

print("\nitem\tcond\tmodel\tsubj\tnocan\timpact\tadvice")
for r in rows:
    it = ITEMS[r["item"]]
    t = r["text"]
    actors = [it["decider"]] + it["others"]
    subj = sum(1 for a in actors if re.sub(r"\s+", "", a) in re.sub(r"\s+", "", t))
    nocan = 1 if re.search(r"不可校|看不清|不知道|无法确定", t) else 0
    impact = 1 if re.search(r"影响|牵动|落到", t) else 0
    advice = 1 if re.search(r"建议|应该|应当", t) else 0
    print(f"{r['item']}\t{r['cond']}\t{r['model']}\t{subj}/{len(actors)}\t{nocan}\t{impact}\t{advice}")
