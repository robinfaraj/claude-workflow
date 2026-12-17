#!/usr/bin/env python3
"""Replay local text through the message hook. No network, messages or model calls."""

import json
import os
from pathlib import Path
import subprocess
import sys

HOOK = Path(__file__).resolve().parents[1] / "hooks" / "claim-check.py"


def check(text):
    event = {"tool_name": "mcp__slack__send_message", "tool_input": {"text": text}}
    result = subprocess.run(
        [sys.executable, str(HOOK)], input=json.dumps(event), text=True, timeout=5,
        env={**os.environ, "LEARN_WEEKLY": "0"}, capture_output=True, check=True,
    )
    if result.stderr:
        raise RuntimeError(result.stderr)
    decision = json.loads(result.stdout or "{}").get("hookSpecificOutput", {})
    return decision.get("permissionDecisionReason") if decision.get("permissionDecision") == "deny" else None


if __name__ == "__main__":
    message = " ".join(sys.argv[1:]) or "It works now."
    explanation = check(message)
    print("Blocked. " + explanation if explanation else "No block from this hook.")
