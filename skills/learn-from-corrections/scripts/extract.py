#!/usr/bin/env python3
"""Collect one day of what the person typed to Claude, across every local account.

    extract.py --date 2026-12-10 [--days 1] [--roots DIR ...] --out inbox.jsonl

Reads the session logs (`<config>/projects/*/*.jsonl`, main sessions only, never
subagents), keeps the person's own messages and drops what tools, hooks and other
sessions wrote. Each message is split into what the person SAID and what they PASTED
(a customer's Slack message, a transcript), because a pasted customer report is a
complaint, not a correction. The assistant's last words before the message ride along
so a correction can be read against what it corrected. Secrets are masked before
anything is written. Output: one JSON line per message, oldest first.
"""

import argparse
import datetime as dt
import glob
import hashlib
import json
import os
import re
import sys

HOME = os.path.expanduser("~")
DEFAULT_ROOTS = [os.path.join(HOME, ".claude", "projects")] + sorted(
    p for p in glob.glob(os.path.join(HOME, ".claude-*", "projects")) if not os.path.islink(p))

# Text that reaches the log as a "user" line but was not typed by the person.
NOT_TYPED = re.compile(
    r"^\s*(<(command-|local-command|system-reminder|task-notification|teammate-message|"
    r"cross-session-message|agent-message|user-prompt-submit-hook|bash-)|"
    r"Another Claude session sent a message|This session is being continued|"
    r"\[Request interrupted|Caveat: The messages below|Read .+ and start\.?$)", re.S)
PASTE = re.compile(r"<pasted_content[^>]*>(.*?)</pasted_content[^>]*>", re.S)
IMAGE_REF = re.compile(r"\[Image(?: #\d+)?(?::[^\]]*)?\]")
ACK = re.compile(r"^(ok(ay)?|yes|yep|ja|go( on)?|continue|weiter|do it|thanks?|danke|cool|nice|sure|y)[.! ]*$", re.I)

SECRETS = [
    (re.compile(r"\b(sk|pk|rk)_(live|test)_[A-Za-z0-9]{8,}"), "[secret]"),
    (re.compile(r"\bsk-[A-Za-z0-9_\-]{16,}"), "[secret]"),
    (re.compile(r"\b(ghp|gho|ghs|github_pat)_[A-Za-z0-9_]{16,}"), "[secret]"),
    (re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}"), "[secret]"),
    (re.compile(r"\bAPI_[A-Fa-f0-9]{24,}"), "[secret]"),
    (re.compile(r"\beyJ[A-Za-z0-9_\-]{20,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"), "[secret]"),
    (re.compile(r"(?i)((api|access|secret|private)[ _-]?(key|token)|password|passwort)\s*[:=]?\s*\S{8,}"), r"\1 [secret]"),
    (re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b(?=[^\n]{0,3}$|\"|\s*\))"), "[id]"),
    (re.compile(r"\b[A-Fa-f0-9]{40,}\b"), "[secret]"),
    (re.compile(r"https://hooks\.slack\.com/\S+"), "[secret]"),
    (re.compile(r"\b(AKIA|ASIA)[A-Z0-9]{16}\b"), "[secret]"),
    (re.compile(r"\bAIza[0-9A-Za-z_\-]{30,}"), "[secret]"),
    (re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._\-]{12,}"), "Bearer [secret]"),
    (re.compile(r"\b([a-z][a-z0-9+]*://)[^\s:/@]+:[^\s@]+@"), r"\1[secret]@"),
    (re.compile(r"(?i)\b(token|secret|key)\s*[:=]\s*\S{8,}"), r"\1: [secret]"),
    # prefix_ keys of any vendor (tsk_..., tcli_..., re_..., phc_...): a short prefix, then a long
    # tail with digits in it, which a snake_case name never has
    (re.compile(r"\b[A-Za-z]{2,6}_(?=[A-Za-z0-9_\-]*\d)[A-Za-z0-9_\-]{20,}"), "[secret]"),
    (re.compile(r"\b(?=[A-Za-z0-9]*\d)(?=[A-Za-z0-9]*[A-Za-z])[A-Za-z0-9]{32,}\b"), "[secret]"),
]


def mask(text):
    for pattern, repl in SECRETS:
        text = pattern.sub(repl, text)
    return text


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        if any(isinstance(p, dict) and p.get("type") == "tool_result" for p in content):
            return ""
        return "\n".join(p.get("text", "") for p in content if isinstance(p, dict) and p.get("type") == "text")
    return ""


def assistant_text(raw):
    if not raw:
        return ""
    try:
        return text_of(json.loads(raw).get("message", {}).get("content"))
    except ValueError:
        return ""


def local_time(ts):
    try:
        return dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone().strftime("%Y-%m-%dT%H:%M:%S")
    except ValueError:
        return ts[:19]


def local_day(ts):
    try:
        moment = dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))
    except ValueError:
        return None
    return moment.astimezone().date()


def account_of(path):
    root = path.split("/projects/")[0]
    return os.path.basename(root)


def project_of(path):
    name = os.path.basename(os.path.dirname(path))
    name = re.sub(r"^-Users-[^-]+-", "", name)
    return re.sub(r"--claude-worktrees-.*$", " (worktree)", name)


def read(path, first, last, seen):
    out, last_assistant = [], ""
    try:
        if dt.date.fromtimestamp(os.path.getmtime(path)) < first:
            return out
        fh = open(path, errors="ignore")
    except OSError:
        return out
    stamps = tuple(f'"timestamp":"{d}' for d in {(first + dt.timedelta(days=i)).isoformat() for i in range(-1, (last - first).days + 2)})
    with fh:
        for raw in fh:
            if '"type":"assistant"' in raw:
                if '"text"' in raw and '"isSidechain":true' not in raw:
                    last_assistant = raw  # parsed only if a message of the day follows
                continue
            if '"type":"user"' not in raw or '"tool_result"' in raw or not any(s in raw for s in stamps):
                continue
            try:
                entry = json.loads(raw)
            except ValueError:
                continue
            if entry.get("isSidechain") or entry.get("isMeta") or entry.get("isCompactSummary"):
                continue
            # Newer logs say where a message came from; trust that over text prefixes. This also
            # drops headless runs (promptSource "sdk"), including this job's own prompt.
            source = entry.get("promptSource")
            origin = (entry.get("origin") or {}).get("kind")
            if source is not None and source not in ("typed", "queued"):
                continue
            if origin is not None and origin != "human":
                continue
            day = local_day(entry.get("timestamp", ""))
            if not day or not (first <= day <= last):
                continue
            text = text_of(entry.get("message", {}).get("content")).strip()
            if not text or NOT_TYPED.match(text):
                continue
            pasted = [p.strip() for p in PASTE.findall(text)]
            said = IMAGE_REF.sub("[image]", PASTE.sub("[pasted]", text)).strip()
            if ACK.match(said) and not pasted:
                continue
            # The same words typed on another day are another hit; a resumed session copies earlier
            # messages into its new log with their original timestamp, so those still match.
            key = hashlib.sha1((entry.get("timestamp", "")[:19] + said + "|".join(pasted)).encode()).hexdigest()[:16]
            if key in seen:
                continue
            seen.add(key)
            out.append({
                "id": key,
                "at": local_time(entry.get("timestamp", "")),
                "account": account_of(path),
                "project": project_of(path),
                "session": os.path.basename(path)[:-6],
                "said": mask(said[:1500]),
                "pasted": [mask(p[:2500]) for p in pasted],
                "after": mask(assistant_text(last_assistant)[-600:]),
            })
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=(dt.date.today() - dt.timedelta(days=1)).isoformat())
    ap.add_argument("--days", type=int, default=1, help="how many days ending on --date")
    ap.add_argument("--roots", nargs="*", default=DEFAULT_ROOTS)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    last = dt.date.fromisoformat(args.date)
    first = last - dt.timedelta(days=args.days - 1)
    seen, rows = set(), []
    for root in args.roots:
        for path in glob.glob(os.path.join(root, "*", "*.jsonl")):
            rows.extend(read(path, first, last, seen))
    rows.sort(key=lambda r: r["at"])
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"{len(rows)} messages from {first} to {last} -> {args.out}")


if __name__ == "__main__":
    sys.exit(main())
