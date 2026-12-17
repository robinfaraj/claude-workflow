#!/usr/bin/env python3
"""Start the next Claude session in the background and check that it runs.

    start-session.py --name "<short name>" --brief <handoff file> [--cwd <repo>] [--account <name|config dir>]

Use the current profile unless --account is supplied. The launched session retains
normal Claude permission checks. Exit 2 means the launch needs inspection.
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


def accounts():
    """name -> config dir, from Maxwell's config, else every ~/.claude* folder that holds an account."""
    found = {}
    try:
        with open(MAXWELL_CONFIG) as settings:
            for line in settings:
                match = re.match(r"\s*account\s*=\s*(\S+)\s+(\S+)", line)
                if match:
                    found[match[1]] = os.path.expanduser(match[2]).rstrip("/")
    except OSError:
        pass
    if not found:
        for d in sorted(glob.glob(os.path.join(HOME, ".claude*"))):
            if os.path.isdir(d) and os.path.exists(os.path.join(d, ".claude.json")):
                found[os.path.basename(d)] = d
    return found


def pick_account(wanted):
    if not wanted:
        config = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(HOME, ".claude")
        return config.rstrip("/"), "same account"
    known = accounts()
    target = known.get(wanted) or os.path.expanduser(wanted).rstrip("/")
    configured = target in known.values() or any(
        os.path.isfile(os.path.join(target, filename)) for filename in (".claude.json", "settings.json")
    )
    if not os.path.isabs(target) or not os.path.isdir(target) or not configured:
        sys.exit(f"Unknown account {wanted!r}. Available accounts: {', '.join(known)}.")
    return target, "as asked"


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
        sessions = json.loads(out)
        if isinstance(sessions, list):
            return next((s for s in sessions if isinstance(s, dict) and s.get("id") == short_id), None)
        return None
    except ValueError:
        return None


def main():
    if os.environ.get("LEARN_DRY_RUN") == "1":
        sys.exit("Not started: the learning job is replaying a day (LEARN_DRY_RUN=1).")
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    source = ap.add_mutually_exclusive_group(required=True)
    source.add_argument("--brief", help="the handoff file the new session reads first")
    source.add_argument("--prompt", help="the first message, when it is not 'Read <brief> and start.'")
    ap.add_argument("--cwd", default=os.getcwd())
    ap.add_argument("--account", help="account name from Maxwell's config, or a config dir")
    args = ap.parse_args()
    if args.brief and not os.path.isfile(os.path.expanduser(args.brief)):
        ap.error("the brief must exist before starting a session")
    prompt = args.prompt or f"Read {os.path.abspath(os.path.expanduser(args.brief))} and start."
    cwd = main_checkout(os.path.abspath(os.path.expanduser(args.cwd)))
    config, why = pick_account(args.account)
    env = clean_env(config)

    uncertain = "Launch unconfirmed. Check claude agents --json before retrying."
    try:
        run = subprocess.run(["claude", "--bg", "-n", args.name, prompt],
                             cwd=cwd, env=env, capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        print(uncertain, file=sys.stderr)
        sys.exit(2)
    text = run.stdout + run.stderr
    if "not trusted" in text.lower():
        sys.exit(f"Not started: {cwd} is not trusted on {account_name(config)}. Start it from a trusted "
                 f"repo folder, or open `claude` there once on that account and accept the folder.")
    line = next((l for l in text.splitlines() if "backgrounded" in l), "")
    parts = [p.strip() for p in line.split("·")]
    if run.returncode != 0 or len(parts) < 2 or not parts[1]:
        print(uncertain, file=sys.stderr)
        sys.exit(2)
    short_id = parts[1]

    # It runs once it has been seen working (or already finished its first turn). "blocked"
    # before that means it waits on a question, such as a first-use prompt.
    session, ran = None, False
    for _ in range(15):
        try:
            session = listed(env, short_id)
        except (OSError, subprocess.SubprocessError):
            break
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
