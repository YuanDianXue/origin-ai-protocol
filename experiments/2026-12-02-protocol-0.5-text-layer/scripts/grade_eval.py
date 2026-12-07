"""Verify the public study data, or regrade the LoRA outputs with the original item key."""
import argparse
import csv
import json
import math
import re
from operator import itemgetter
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
CHECKPOINTS = ("base", "o5_c8", "o5_c16", "o5_c24", "g_c8", "g_c16", "g_c24")
BUDGETS = ("low", "high")


def read_jsonl(path):
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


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


def index_rows(rows, *fields):
    row_key = itemgetter(*fields)
    indexed = {}
    for row in rows:
        key = row_key(row)
        if key in indexed:
            raise ValueError(f"Duplicate record: {key}")
        indexed[key] = row
    return indexed


def summarize_cards(data_dir):
    fields = ("group", "n", "item", "budget")
    runs = index_rows(read_jsonl(data_dir / "matrix.jsonl"), *fields)
    labels = index_rows(json.loads((data_dir / "graded.json").read_text(encoding="utf-8")), *fields)
    if runs.keys() != labels.keys():
        raise ValueError("matrix.jsonl and graded.json cover different runs")

    items = {item for _, n, item, _ in runs if n == 24}
    panel = {key for key in runs if key[1] == 24}
    expected = {(group, 24, item, budget)
                for group in ("o5", "g") for item in items for budget in BUDGETS}
    if len(items) != 12 or panel != expected:
        raise ValueError("Expected both card conditions and both budgets for 12 shared items")

    with (data_dir / "card24-review.csv").open(encoding="utf-8-sig", newline="") as stream:
        reviews = index_rows(csv.DictReader(stream), "item")
    if reviews.keys() != items:
        raise ValueError("The original review and the 24-card panel cover different items")

    print("group\toutputs\treported_correct\tstop_ok\tall_required\t"
          "both_valid_no_forbid\tinput_tok\toutput_tok\ttotal_tok")
    for group in ("o5", "g"):
        group_keys = [key for key in panel if key[0] == group]
        reported_correct = 0
        for review in reviews.values():
            count = int(review[f"{group}_correct"])
            if int(review["outputs_per_arm"]) != len(BUDGETS) or not 0 <= count <= len(BUDGETS):
                raise ValueError(f"Invalid original review count for {review['item']}/{group}")
            reported_correct += count
        stop_ok = all_required = both = input_tokens = output_tokens = 0
        for key in group_keys:
            run, label = runs[key], labels[key]
            if not run["ok"] or len(run["picked"]) != 3:
                raise ValueError(f"Expected a completed run with three retrieved cards: {key}")
            if (run["in"], run["out"]) != (label["inTok"], label["outTok"]):
                raise ValueError(f"Token counts in the run and scoring record differ: {key}")
            complete = label["mustHit"] == label["mustTotal"]
            stop_ok += label["stopOk"]
            all_required += complete
            both += label["stopOk"] and complete and not label["forbid"] and not label["parseFail"]
            input_tokens += run["in"]
            output_tokens += run["out"]
        print(group, len(group_keys), reported_correct, stop_ok, all_required, both, input_tokens, output_tokens,
              input_tokens + output_tokens, sep="\t")


def summarize_eval(data_dir, items_path, output_path):
    rows = index_rows(read_jsonl(data_dir / "eval.jsonl"), "ckpt", "budget", "item")
    items = None
    if items_path is not None:
        records = json.loads(items_path.read_text(encoding="utf-8"))["test"]
        items = index_rows(records, "id")

    totals = {}
    for (checkpoint, budget, item), row in rows.items():
        key = f"{checkpoint}|{budget}"
        entry = totals.setdefault(key, {"n": 0, "in": 0, "out": 0, "wall": 0.0})
        entry["n"] += 1
        entry["in"] += row["in"]
        entry["out"] += row["out"]
        entry["wall"] += row["wall_s"]
        if items is None:
            scores = {"fmt": int(isinstance(row["obj"], dict))}
        else:
            scores = grade(row["obj"], items[item])
        for name, value in scores.items():
            entry[name] = entry.get(name, 0) + value

    if items is None:
        archived = json.loads((data_dir / "agg.json").read_text(encoding="utf-8"))
        item_ids = {item for _, _, item in rows}
        expected = {(checkpoint, budget, item)
                    for checkpoint in CHECKPOINTS for budget in BUDGETS for item in item_ids}
        if len(item_ids) != 12 or rows.keys() != expected:
            raise ValueError("Expected 12 shared items in each of the 14 archived evaluation groups")
        if totals.keys() != archived.keys():
            raise ValueError("Evaluation groups differ from agg.json")
        for key, measured in totals.items():
            for field, value in measured.items():
                reference = archived[key][field]
                matches = (math.isclose(value, reference, rel_tol=0, abs_tol=1e-8)
                           if field == "wall" else value == reference)
                if not matches:
                    raise ValueError(f"{key}/{field}: observed {value}, archived {reference}")
        print(f"Verified {len(rows)} outputs in {len(totals)} groups against agg.json "
              "(counts, parsed JSON objects, input/output tokens, summed seconds).")
        print("Full relation scoring requires --items with the original test key.")
        return

    print("ckpt\tbudget\tn\tfmt%\tscore/3\tcost%\texit%\tconflict%\tout_tok\ttok/run")
    for ck in CHECKPOINTS:
        for budget in BUDGETS:
            entry = totals.get(f"{ck}|{budget}")
            if entry:
                n = entry["n"]
                print(f"{ck}\t{budget}\t{n}\t{100*entry['fmt']/n:.0f}\t{entry['score']/n:.2f}\t"
                      f"{100*entry['cost']/n:.0f}\t{100*entry['exit']/n:.0f}\t{100*entry['conflict']/n:.0f}\t"
                      f"{entry['out']}\t{entry['out']/n:.0f}")
    if output_path:
        with output_path.open("x", encoding="utf-8") as stream:
            json.dump(totals, stream, ensure_ascii=False, indent=1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--cards", action="store_true", help="Recount the 24-card prompt comparison.")
    mode.add_argument("--items", type=Path, help="Original items_subject.json for full LoRA scoring.")
    parser.add_argument("--data-dir", type=Path, default=DATA, help="Directory containing archived run data.")
    parser.add_argument("--output", type=Path, help="Save full LoRA scores to a new JSON file.")
    args = parser.parse_args()
    if args.output and not args.items:
        parser.error("--output requires --items")
    try:
        if args.cards:
            summarize_cards(args.data_dir)
        else:
            summarize_eval(args.data_dir, args.items, args.output)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
