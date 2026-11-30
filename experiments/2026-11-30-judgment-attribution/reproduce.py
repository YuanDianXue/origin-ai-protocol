"""Score the published responses or repeat the four runs on a local GGUF."""
import argparse
from contextlib import closing
import csv
import hashlib
import json
import re
import time
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT = json.loads((ROOT / "inputs.json").read_text(encoding="utf-8"))
SETTINGS = json.loads((ROOT / "settings.json").read_text(encoding="utf-8"))
QUESTIONS = {q["id"]: q for q in INPUT["questions"]}
ARMS = {"O": "原协议", "P": "追加执行说明", "F": "追加说明并用三行答卷", "S": "追加说明并用中文短答"}
STAGES = {"U": "首轮缺材料", "I": "旁证", "Y": "足以确认", "N": "足以否定"}
OPTIONS = {"能据此确认符合条件。": "符合", "能据此确认不符合条件。": "不符合",
           "现有信息不足以判定。": "待定"}


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def system(arm):
    return INPUT["system_O"] + ("" if arm == "O" else INPUT["candidate_suffix"])


def message(role, text):
    return f"<|im_start|>{role}\n{text}<|im_end|>\n"


def prompt(arm, q, previous):
    suffix = INPUT["answer_instructions"]["OP" if arm in "OP" else arm]

    def user(question):
        return message("user", question["user"] + "\n\n" + suffix)

    history = message("system", system(arm))
    parent = q["parent"]
    if parent:
        history += user(QUESTIONS[parent]) + message("assistant", previous[parent])
    return history + user(q) + "<|im_start|>assistant\n"


def predicted_letter(arm, raw, choices):
    text = unicodedata.normalize("NFKC", raw).strip()
    first = text.splitlines()[0].strip() if text else ""
    if arm == "S":
        m = re.fullmatch(r"(?:(?:判断|答案)\s*:\s*)?(仍待定|待定|符合|不符合)[。.!！]?", first)
        if m:
            value = "待定" if m[1] == "仍待定" else m[1]
            return choices[value]
        return ""
    if arm == "F":
        labels = re.findall(r"^\s*答案\s*:\s*([^\n]+)", text.replace("**", ""), re.M)
        if len(labels) != 1:
            return ""
        first = labels[0].strip()
    first = re.sub(r"^(?:最终答案|答案|final answer|answer)\s*:?\s*", "",
                   first.replace("**", "").replace("`", ""), flags=re.I)
    m = re.match(r"^(?:选项\s*)?[(\[]?([ABC])[)\]]?(?=$|[\s.:、,。;；，-])", first, re.I)
    return m[1].upper() if m else ""


def score(directory):
    reference = {}
    if directory.resolve() == (ROOT / "raw").resolve():
        with (ROOT / "paired.csv").open(encoding="utf-8-sig", newline="") as f:
            reference = {r["题号"]: r for r in csv.DictReader(f)}
        if reference.keys() != QUESTIONS.keys():
            raise ValueError("The CSV question IDs do not match inputs.json")
    print("组  " + "  ".join(STAGES.values()) + "  合计  有效输出  长度截断  情境四项全对")
    for arm, name in ARMS.items():
        previous, correct = {}, {}
        valid = truncated = 0
        conf = SETTINGS["OP" if arm in "OP" else arm]
        if sha(system(arm)) != conf["system_sha256"][arm]:
            raise ValueError(f"{arm}: system prompt hash mismatch")
        for line in (directory / f"{arm}.jsonl").read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            ident = row["id"]
            q = QUESTIONS[ident]
            if ident in previous or row["arm"] != arm or row["parent"] != q["parent"]:
                raise ValueError(f"{arm}/{ident}: invalid answer record")
            if sha(prompt(arm, q, previous)) != row["prompt_sha256"]:
                raise ValueError(f"{arm}/{ident}: input hash mismatch")
            letters = {OPTIONS[label]: letter for letter,label in re.findall(r"^\(([ABC])\) (.+)$", q["user"], re.M)}
            stage = ident.split("-")[1]
            gold = letters[{"U": "待定", "I": "待定", "Y": "符合", "N": "不符合"}[stage]]
            answer = predicted_letter(arm, row["raw"], letters)
            previous[ident] = row["raw"]
            correct[ident] = answer == gold
            valid += bool(answer)
            truncated += row["finish"] == "length"
            if reference:
                r = reference[ident]
                if (gold, answer, row["raw"]) != (r["标准字母"], r[name+"·选项"], r[name+"·实际答卷"]):
                    raise ValueError(f"{arm}/{ident}: CSV and raw answer differ")
        if previous.keys() != QUESTIONS.keys():
            raise ValueError(f"{arm}: missing answers")
        by_stage = [sum(v for i,v in correct.items() if i.endswith("-"+k)) for k in STAGES]
        families = {i.split("-")[0] for i in QUESTIONS}
        complete = sum(all(correct[f"{f}-{s}"] for s in STAGES) for f in families)
        print(arm, *by_stage, sum(correct.values()), valid, truncated, complete, sep="    ")


def generate(model_path, dest):
    from llama_cpp import Llama

    dest.mkdir(parents=True, exist_ok=False)
    for group, cfg in SETTINGS.items():
        seed = cfg["seed"]

        def order(q):
            return sha(f"{seed}:" + (q["parent"] or q["id"])), bool(q["parent"]), q["id"]

        decoder = {k: cfg[k] for k in ("n_ctx", "n_batch", "n_ubatch", "n_threads", "n_threads_batch")}
        sampling = {k: cfg[k] for k in ("temperature", "top_k", "top_p", "repeat_penalty", "seed")}
        with closing(Llama(model_path=str(model_path), seed=seed, use_mmap=True, verbose=False, **decoder)) as model:
            for arm in group:
                previous = {}
                model.reset()
                with (dest / f"{arm}.jsonl").open("x", encoding="utf-8") as out:
                    for q in sorted(QUESTIONS.values(), key=order):
                        text = prompt(arm, q, previous)
                        tokens = model.tokenize(text.encode("utf-8"), add_bos=False, special=True)
                        start = time.perf_counter()
                        result = model.create_completion(prompt=tokens, max_tokens=cfg["max_new_tokens"],
                                                         stop=["<|im_end|>", "<|im_start|>"], **sampling)
                        choice = result["choices"][0]
                        row = dict(id=q["id"], arm=arm, parent=q["parent"], prompt_sha256=sha(text),
                                   raw=choice["text"], finish=choice["finish_reason"],
                                   prompt_tok=result["usage"]["prompt_tokens"], output_tok=result["usage"]["completion_tokens"],
                                   seconds=round(time.perf_counter()-start, 4))
                        out.write(json.dumps(row, ensure_ascii=False) + "\n")
                        out.flush()
                        previous[q["id"]] = row["raw"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    cmds = parser.add_subparsers(dest="command", required=True)
    verify = cmds.add_parser("score")
    verify.add_argument("--raw", type=Path, default=ROOT / "raw")
    replay = cmds.add_parser("run")
    replay.add_argument("model", type=Path, help="Path to the Q4_K_M GGUF")
    replay.add_argument("output", type=Path, help="New directory for generated answers")
    args = parser.parse_args()
    if args.command == "score":
        score(args.raw)
    else:
        generate(args.model, args.output)
