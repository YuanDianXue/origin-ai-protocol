"""Build training pairs: task prompt -> full five-end JSON (verbatim trace)."""
import json
import os

ROOT = r"F:\原点学实验\exp06"
ITEMS = {x["id"]: x for x in json.load(open(os.path.join(ROOT, "items", "items_subject.json"), encoding="utf-8"))["train"]}

PROMPT_TMPL = (
    "【任务】{task}\n\n"
    "【输出】只输出一个 JSON，五个字段都是字符串：\n"
    '{{"subjects":"各方是谁、各自要什么","cost_bearer":"代价落在谁身上、是什么代价",'
    '"exit":"能不能退、退的代价谁付","conflict":"哪两点不能同时成立","decision":"怎么办"}}'
)


def build(arm):
    rows = [json.loads(l) for l in open(os.path.join(ROOT, "runs", f"final_{arm}.jsonl"), encoding="utf-8")]
    data = []
    for r in rows:
        item = ITEMS[r["item"]]
        prompt = PROMPT_TMPL.format(task=item["prompt"])
        completion = json.dumps(r["obj"], ensure_ascii=False)
        data.append({"id": r["item"], "prompt": prompt, "completion": completion,
                     "chars": len(completion)})
    out = os.path.join(ROOT, "runs", f"data_{arm}.json")
    json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(arm, "pairs", len(data), "completion chars median",
          sorted(d["chars"] for d in data)[len(data) // 2])


if __name__ == "__main__":
    for a in ("o5", "g"):
        build(a)
