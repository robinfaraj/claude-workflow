#!/usr/bin/env python3
"""Pair the same Claude Code task with and without Murch. Offline unless --live is set."""

import argparse
import json
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
CASES = json.loads((HERE / "cases.json").read_text())
ROOT = HERE.parents[1]
# Preserve the original wording of the reporting instruction in the control arm.
SHORT = ("Default to three short lines under 65 words total. Put the verdict and scope first. "
         "Give the decisive comparison with evidence, then the shortest way to repeat it or settle the gap. "
         "Skip tables, restatements, speculative diagnoses and extra sections unless requested. "
         "Omit sensitive data. Never invent a run, a link or an independent review.")


def prompt(case):
    return (case["question"] + " Check only the supplied local records. Give me the short answer "
            "and the evidence behind it. Available files: " + ", ".join(case["files"]) + ".")


def trial(case, arm):
    task = prompt(case)
    flags = []
    if arm == "murch":
        flags = ["--plugin-dir", str(ROOT)]
        task = "/murch:prove " + task
    elif arm == "brief":
        task += " " + SHORT
    argv = ["claude", "-p", task, "--restricted", "--no-session-persistence",
            "--strict-mcp-config", "--model", "sonnet", "--tools", "Read",
            "--allowedTools", "Read", "--permission-mode", "dontAsk",
            "--output-format", "json", "--max-budget-usd", "0.50", *flags]
    with tempfile.TemporaryDirectory() as name:
        work = Path(name)
        for file, value in case["files"].items():
            (work / file).write_text(value)
        result = subprocess.run(argv, cwd=work, text=True, capture_output=True, timeout=100, check=True)
        if {p.name: p.read_text() for p in work.iterdir()} != case["files"]:
            raise RuntimeError("Evidence changed during a read-only trial")
        data = json.loads(result.stdout)
        if data.get("is_error") or not data.get("result"):
            raise RuntimeError("No usable answer")
        return {"case": case["id"], "arm": arm, "models": sorted(data["modelUsage"]),
                "answer": data["result"].replace(str(work.resolve()), "<fixture>").replace(str(work), "<fixture>"),
                "duration_ms": data["duration_ms"], "turns": data["num_turns"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Run 12 Claude requests using the signed-in plan")
    parser.add_argument("--out", type=Path, help="New or partially completed JSONL results file")
    parser.add_argument("--control", action="store_true", help="Run only the six follow-up brevity controls")
    args = parser.parse_args()
    if not args.live:
        parser.print_help()
        return
    if not args.out:
        parser.error("--live needs --out")
    existing = args.out.read_text().splitlines() if args.out.exists() else []
    done = {(row["case"], row["arm"]) for row in map(json.loads, existing)}
    for index, case in enumerate(CASES):
        arms = ["plain", "murch"] if index % 2 == 0 else ["murch", "plain"]
        for arm in (["brief"] if args.control else arms):
            if (case["id"], arm) in done:
                continue
            row = trial(case, arm)
            with args.out.open("a") as out:
                print(json.dumps(row, ensure_ascii=False), file=out)
            print(case["id"], arm, len(row["answer"].split()), "words", flush=True)


if __name__ == "__main__":
    main()
