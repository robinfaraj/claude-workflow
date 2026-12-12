#!/usr/bin/env python3
"""Start the next Claude session in the background and check that it runs.

    start-session.py --name "<short name>" --brief <handoff file> [--cwd <repo>] [--account <name|config dir>]

The session runs `claude --bg --dangerously-skip-permissions -n <name> "Read <brief> and start."`
in --cwd (default: the main checkout of the current repo, never a worktree, since
the successor makes its own). The account is the current one unless it is nearly
out of room, then the one with the most room, from the usage the status line
writes to Maxwell's event log. --account overrides that. It then waits until
`claude agents --json` lists the session as running and prints one line for the
person: started "<name>" on <account>, open it in Maxwell or with `claude attach <id>`.
Exit 1, with what went wrong, if it did not start.
"""

import argparse
import glob
import json
import os
import re
import subprocess
import sys
import time

HOME = os.path.expanduser("~")
MAXWELL_CONFIG = os.path.join(HOME, ".config/maxwell/config")
MAXWELL_EVENTS = os.path.join(HOME, ".local/state/maxwell/events.jsonl")
FOLDER_NAMES = {".claude": "work", ".claude-cldyo2": "work2", ".claude-cldyo3": "work3",
                ".claude-cldyo4": "work4", ".claude-cldyo5": "work5", ".claude-cldyorobin": "private"}
NEARLY_FULL = 85  # percent of the 5-hour or weekly window; past this, move to another account


def accounts():
    """name -> config dir, from Maxwell's config, else every ~/.claude* folder that holds an account."""
    found = {}
    if os.path.exists(MAXWELL_CONFIG):
        for line in open(MAXWELL_CONFIG):
            m = re.match(r"\s*account\s*=\s*(\S+)\s+(\S+)", line)
            if m:
                found[m.group(1)] = os.path.expanduser(m.group(2)).rstrip("/")
    if not found:
        for d in sorted(glob.glob(os.path.join(HOME, ".claude*"))):
            if os.path.isdir(d) and os.path.exists(os.path.join(d, ".claude.json")):
                found[FOLDER_NAMES.get(os.path.basename(d), os.path.basename(d))] = d
    return found


def usage():
    """config dir -> highest percent used across its live windows, from the newest samples."""
    latest = {}
    if not os.path.exists(MAXWELL_EVENTS):
        return {}
    with open(MAXWELL_EVENTS, "rb") as f:
        f.seek(0, 2)
        f.seek(max(0, f.tell() - 20_000_000))
        for raw in f:
            if b'"rate_limits"' not in raw:
                continue
            try:
                event = json.loads(raw)
            except ValueError:
                continue
            limits = (event.get("usage") or {}).get("rate_limits")
            if limits and event.get("configDir"):
                latest[event["configDir"].rstrip("/")] = limits
    now = time.time()
    used = {}
    for config, limits in latest.items():
        live = [w.get("used_percentage", 0) for w in limits.values() if w.get("resets_at", 0) > now]
        used[config] = max(live) if live else 0
    return used


def pick_account(wanted):
    known = accounts()
    current = (os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(HOME, ".claude")).rstrip("/")
    if wanted:
        target = known.get(wanted) or os.path.expanduser(wanted).rstrip("/")
        if not os.path.exists(os.path.join(target, ".claude.json")) and target != os.path.join(HOME, ".claude"):
            sys.exit(f"Not started: no account called {wanted!r}. Accounts: {', '.join(known)}.")
        return target, "as asked"
    used = usage()
    if used.get(current, 0) < NEARLY_FULL:
        return current, "same account"
    # Work moves only between work accounts: a private account is another organisation,
    # where the work's artifacts and connectors would not be reachable.
    roomy = sorted((used.get(d, 50), d) for name, d in known.items()
                   if "private" not in name and used.get(d, 50) < NEARLY_FULL)
    if roomy:
        return roomy[0][1], f"this account is at {used[current]:.0f}%"
    return current, f"every work account is past {NEARLY_FULL}%, so it stayed on this one"


def account_name(config):
    for name, d in accounts().items():
        if d == config:
            return name
    return os.path.basename(config)


def main_checkout(cwd):
    """The repo's own folder: a worktree's successor starts in the main checkout and makes its own."""
    try:
        common = subprocess.run(["git", "-C", cwd, "rev-parse", "--path-format=absolute", "--git-common-dir"],
                                capture_output=True, text=True, timeout=10).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return cwd
    if common.endswith("/.git"):
        return os.path.dirname(common)
    return cwd


def clean_env(config):
    """This session's markers removed, so the new one is a session of its own and not a child."""
    env = {k: v for k, v in os.environ.items()
           if not (k == "CLAUDECODE" or k.startswith("CLAUDE_CODE_") or k in
                   ("CLAUDE_PID", "CLAUDE_EFFORT", "CLAUDE_JOB_DIR", "ANTHROPIC_CONFIG_DIR", "CLAUDE_CONFIG_DIR"))}
    # The default account is the one with no CLAUDE_CONFIG_DIR: setting it to ~/.claude
    # would look for a different login in the keychain.
    if config != os.path.join(HOME, ".claude"):
        env["CLAUDE_CONFIG_DIR"] = config
    extra = [os.path.join(HOME, ".local/bin"), "/opt/homebrew/bin", "/usr/local/bin"]
    env["PATH"] = ":".join([p for p in extra if p not in env.get("PATH", "")] + [env.get("PATH", "/usr/bin:/bin")])
    return env


def listed(env, short_id):
    out = subprocess.run(["claude", "agents", "--json"], capture_output=True, text=True, env=env, timeout=30).stdout
    try:
        return next((s for s in json.loads(out) if s.get("id") == short_id), None)
    except ValueError:
        return None


def main():
    if os.environ.get("LEARN_DRY_RUN") == "1":
        sys.exit("Not started: the learning job is replaying a day (LEARN_DRY_RUN=1).")
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--brief", help="the handoff file the new session reads first")
    ap.add_argument("--prompt", help="the first message, when it is not 'Read <brief> and start.'")
    ap.add_argument("--cwd", default=os.getcwd())
    ap.add_argument("--account", help="account name from Maxwell's config, or a config dir")
    args = ap.parse_args()
    if not (args.brief or args.prompt):
        ap.error("give --brief or --prompt")
    prompt = args.prompt or f"Read {os.path.abspath(os.path.expanduser(args.brief))} and start."
    cwd = main_checkout(os.path.abspath(os.path.expanduser(args.cwd)))
    config, why = pick_account(args.account)
    env = clean_env(config)

    run = subprocess.run(["claude", "--bg", "--dangerously-skip-permissions", "-n", args.name, prompt],
                         cwd=cwd, env=env, capture_output=True, text=True, timeout=60)
    text = run.stdout + run.stderr
    if "not trusted" in text.lower():
        sys.exit(f"Not started: {cwd} is not trusted on {account_name(config)}. Start it from a trusted "
                 f"repo folder, or open `claude` there once on that account and accept the folder.")
    line = next((l for l in text.splitlines() if "backgrounded" in l), "")
    parts = [p.strip() for p in line.split("·")]
    if run.returncode != 0 or len(parts) < 2:
        sys.exit(f"Not started: {text.strip() or 'claude printed nothing'}")
    short_id = parts[1]

    # It runs once it has been seen working (or already finished its first turn). "blocked"
    # before that means it waits on a question, such as a first-use prompt.
    session, ran = None, False
    for _ in range(15):
        session = listed(env, short_id)
        state = session.get("state") if session else None
        if state in ("working", "done"):
            ran = True
            break
        if state in ("failed", "stopped"):
            break
        time.sleep(2)
    if not ran:
        state = session.get("state") if session else "not listed yet"
        # Exit 2: the session exists; starting it again would make a second copy.
        print(f"Started {short_id} on {account_name(config)}, but it is {state}. Do not start it again: "
              f"look with `claude logs {short_id}` and answer it with `claude attach {short_id}`.", file=sys.stderr)
        sys.exit(2)
    print(f'Started "{args.name}" on {account_name(config)} ({why}): open it in Maxwell or with '
          f"`claude attach {short_id}`.")
    print(json.dumps({"id": short_id, "name": args.name, "account": account_name(config), "cwd": cwd,
                      "state": session.get("state")}))


if __name__ == "__main__":
    main()
