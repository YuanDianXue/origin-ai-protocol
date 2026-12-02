"""Structural-only verification of stored traces; pick the best attempt per item.

No semantic judgement here (that is the agent audit's job, logged separately).
"""
import json
import os
import sys

ROOT = r"F:\原点学实验\exp06"
ITEMS = json.load(open(os.path.join(ROOT, "items", "items_subject.json"), encoding="utf-8"))["train"]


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


def main(arm):
    src = os.path.join(ROOT, "runs", f"traces8_{arm}.jsonl")
    dst = os.path.join(ROOT, "runs", f"final_{arm}.jsonl")
    rows = [json.loads(l) for l in open(src, encoding="utf-8")] if os.path.exists(src) else []
    by = {}
    for r in rows:
        by.setdefault(r["item"], []).append(r)

    picked, missing = [], []
    for item in ITEMS:
        best = None
        for r in by.get(item["id"], []):
            ok, bad = check(r["obj"])
            if ok:
                r["problems"] = []
                best = r
                break
        if best:
            picked.append(best)
        else:
            missing.append(item["id"])
    with open(dst, "w", encoding="utf-8") as f:
        for r in picked:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(json.dumps({"arm": arm, "picked": len(picked), "missing": missing,
                      "attempts_seen": len(rows)}, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1])
