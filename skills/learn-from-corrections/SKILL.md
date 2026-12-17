---
name: learn-from-corrections
description: Run an explicitly requested review of local conversation histories for recurring corrections.
disable-model-invocation: true
---

# Learn from corrections

Only when explicitly installed, runs every night at 03:30 from launchd and needs nobody: it uses the first local account that is signed in and has usage left. `scripts/install.sh` sets up the store, the job, and a SessionStart hook in every local account that loads `core.md` (and a `FAILED` note when the last night failed). By hand: `scripts/nightly.sh` (every day of the last week with no log yet, oldest first; a day that failed is tried again the next night) or `scripts/nightly.sh YYYY-MM-DD` for one day.

The local store contains sensitive information. The job sends selected content to Claude for processing and may send an enabled weekly summary. Review access before installation. Store layout (`~/.claude/taste/`, its own git repo): `core.md` (the one-page profile every session loads), `areas/*.md` (detail per area, loaded only when that work comes up), `themes.json` (what repeats), `log/`, `weekly/`. This repo holds only the mechanism.

One night:
1. `scripts/extract.py` writes the day's messages to `inbox/<date>.jsonl`: what the person said, what they pasted, and the assistant's words just before. Masking is best effort. Review the data policy before running this across accounts.
2. A headless session with no connectors (it reads pasted text from other people) follows `references/nightly.md`: it sorts each message by `references/routing.md`, writes `inbox/<date>.classified.json`, runs `scripts/themes.py merge`, and does what that prints: write or move a taste entry, start a check session, start a shared-cause session for a repeated customer complaint.
3. Every change to the store is one git commit, so any of it can be reverted. On Saturday nights it writes the weekly summary; a run that can only send one Slack message delivers it, trying each account until one with Slack sends it, and again the next night if none could.

Do not install, run, start sessions or send messages in response to a status question.

Asked what it learned: read `log/` and `themes.json` in the store and answer from them; don't load whole logs.
