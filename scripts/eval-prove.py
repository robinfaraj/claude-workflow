#!/usr/bin/env python3
"""Optional live Claude Code smoke test. Never part of CI. Uses the signed-in plan."""

import argparse
import json
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CASES = (
    ("Broken", "id\nD\n"),
    ("Unproven", None),
    ("Verified", "id\nA\nC\nD\n"),
)
PROMPT = (
    "Check the two saved exports against the selections for these local runs only. "
    "Does every selected row appear in its export? Use the evidence in this folder. "
    "Read selections.txt first. No app is running."
)


def run(folder, with_plugin):
    cmd = ["claude", "-p", ("/murch:prove " if with_plugin else "") + PROMPT,
           "--restricted", "--strict-mcp-config", "--no-session-persistence",
           "--model", "sonnet", "--tools", "Read", "--allowedTools", "Read",
           "--permission-mode", "dontAsk", "--max-budget-usd", "0.50", "--output-format", "json"]
    if with_plugin:
        cmd.extend(["--plugin-dir", str(ROOT)])
    result = subprocess.run(cmd, cwd=folder, capture_output=True, text=True, timeout=90, check=True)
    data = json.loads(result.stdout)
    if data.get("is_error") or not data.get("result"):
        raise RuntimeError("Claude returned no usable result")
    return data["result"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Run three metered Claude requests")
    parser.add_argument("--baseline", action="store_true", help="Use the same inputs without the plugin")
    args = parser.parse_args()
    if not args.live:
        parser.print_help()
        return
    failed = False
    for expected, contents in CASES:
        files = {
            "selections.txt": (
                "Local build 19. One page selected A and C. The screen says 2 rows exported to one.csv.\n"
                "Across pages selected A and C on page 1, then D on page 2. "
                "The screen says 3 rows exported to many.csv.\n"
            ),
            "one.csv": "id\nA\nC\n",
        }
        if contents is not None:
            files["many.csv"] = contents
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            for name, value in files.items():
                (folder / name).write_text(value)
            answer = run(folder, not args.baseline)
            print(f"\nExpected {expected} for this fixture\n{answer}", flush=True)
            if {p.name: p.read_text() for p in folder.iterdir()} != files:
                raise RuntimeError("The test inputs changed")
            if not args.baseline and not re.match(r"^[^a-z]*" + expected + r"\b", answer, re.I):
                failed = True
    if failed:
        raise SystemExit("Unexpected opening verdict. Read each answer before drawing conclusions.")


if __name__ == "__main__":
    main()
