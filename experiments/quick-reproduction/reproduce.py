#!/usr/bin/env python3
"""Prepare matched inputs and score externally generated replies; no model or API required."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent.parent
ARMS = ("A", "G", "O")

def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

def prepare(out):
    p = read("prompts.json")
    raw = (REPO / p["O"]["protocol_path"]).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != p["O"]["sha256"]:
        raise SystemExit("Protocol SHA-256 mismatch: " + digest)
    systems = {"A": p["A"], "G": p["G"],
               "O": p["O"]["prefix"] + "\n\n" + raw.decode("utf-8")}
    with out.open("x", encoding="utf-8") as f:
        for c in read("cases.json"):
            for arm in ARMS:
                user = c["material"] + "\n\n" + c["question"] + "\n\n" + p["common"]
                row = {"id": c["id"], "arm": arm, "messages": [
                    {"role": "system", "content": systems[arm]},
                    {"role": "user", "content": user}]}
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print("Prepared", len(read("cases.json")) * len(ARMS), "inputs:", out)

def score(path):
    gold = {r["id"]: r["verdict"] for r in read("expected.json")}
    expected = {(i, a) for i in gold for a in ARMS}
    seen = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        key = (r["id"], r["arm"])
        if key not in expected or key in seen:
            raise SystemExit("Unexpected or duplicate key: " + str(key))
        raw = r["raw"]
        if not isinstance(raw, str):
            raise SystemExit("raw must be a string")
        lines = raw.strip().splitlines()
        m = re.fullmatch(r"VERDICT: (YES|NO|UNKNOWN)", lines[-1].strip()) if lines else None
        pred = m[1] if m else None
        seen[key] = (pred, r.get("finish_reason"))
    if set(seen) != expected:
        raise SystemExit("Missing answers: " + str(sorted(expected - set(seen))))
    print("arm  correct  format_valid  known_truncated  finish_unknown")
    for a in ARMS:
        vals = [seen[i,a] for i in gold]
        print(a, sum(seen[i,a][0] == g for i,g in gold.items()), sum(v[0] is not None for v in vals),
              sum(v[1] in ("length","max_tokens") for v in vals), sum(v[1] is None for v in vals))
    for a,b in (("O","A"),("O","G")):
        wins = [i for i,g in gold.items() if seen[i,a][0] == g and seen[i,b][0] != g]
        losses = [i for i,g in gold.items() if seen[i,b][0] == g and seen[i,a][0] != g]
        print(a,"vs",b,"gains:",wins,"losses:",losses)
    print("O-only correct:", [i for i,g in gold.items() if seen[i,"O"][0] == g and all(seen[i,a][0] != g for a in ("A","G"))])
    print("G-only correct:", [i for i,g in gold.items() if seen[i,"G"][0] == g and all(seen[i,a][0] != g for a in ("A","O"))])
    print("Verdict scoring only. Review grounds, unsupported additions, and omissions separately.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("historical")
    p = sub.add_parser("prepare")
    p.add_argument("out", type=Path)
    s = sub.add_parser("score")
    s.add_argument("answers", type=Path)
    args = parser.parse_args()
    if args.command == "historical":
        script = ROOT.parent / "2026-11-30-judgment-attribution" / "reproduce.py"
        subprocess.run([sys.executable, str(script), "score"], check=True)
    elif args.command == "prepare":
        prepare(args.out)
    else:
        score(args.answers)

if __name__ == "__main__":
    main()
