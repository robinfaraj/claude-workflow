---
name: handoff-to-new-session
description: Write a brief and start a fresh session on it yourself, instead of continuing a long session or having the user paste context or start sessions by hand. Use when the user types /handoff-to-new-session, or says "start a new session for this", "write a prompt for another session", "hand this over", or when a session has grown very long and the topic is changing.
---

# Hand off to a fresh session

Work to hand over: $ARGUMENTS (default: what is still open in this session)

The user does nothing by hand: you write the brief, start the next session, check it runs and close this one out. Never end with a command for them to type or "run /close-session-safely before you close this".

## 1. Write the brief
A session with no memory of this one must be able to act on it. Save it as a markdown file in the project's notes or scratch folder (never `$CLAUDE_JOB_DIR`, which is deleted with this session). In this order:
1. **The one outcome** that session owns, and what done looks like.
2. **State today.** What is built, what is live, which branch, PR and worktree, what was tried and ruled out.
3. **Decisions already made** by the user. The new session must not reopen them.
4. **Read first.** Exact paths: docs, decision records, memories, skills and ticket links. Point to files; do not paste them. An approved artifact or spec goes in as its link plus its local copy (`~/artifacts/<slug>/`, listed in `~/artifacts/INDEX.md`), never the link alone: a link made on another account answers 403.
5. **Boundaries.** What other sessions are working on, so it does not touch that. What needs the user's approval.
6. **How to work.** One line: "Work to `/apply-quality-bar`; run `/review-until-polished` before showing anything; at the end, close out as `/close-session-safely` says."
7. **First three steps.**

Keep it under a page.

## 2. Start the next session
Run, from the repo you are in:

    python3 ${CLAUDE_SKILL_DIR}/scripts/start-session.py --name "<short name>" --brief <brief path>

It starts `claude --bg --dangerously-skip-permissions -n "<short name>" "Read <brief> and start."` in the repo's main checkout (the new session makes its own worktree), on this account unless it is nearly out of room, then on the work account with the most room (`--account <name>` when the user named one), and waits until `claude agents --json` shows it working. Background sessions only start in a trusted folder: the repo itself, such as `~/projects/tinkers-workspace/tinkers`, not the folder above it. Exit 1 means nothing started: fix the cause (another folder, another account) and run it again. Exit 2 means it started but is not working yet: never start it again; read `claude logs <id>` and fix what it waits on. Tell the user only what you could not fix.

## 3. Close this session out
Do everything `/close-session-safely` lists (commit and push, tickets with a link to the brief, cleanup, memory), then tell the user in one line: started "<name>" on <account>, open it in Maxwell or with `claude attach <id>`. Add one line if anything in this session is still open and where it is tracked.
