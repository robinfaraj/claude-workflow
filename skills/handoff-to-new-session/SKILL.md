---
name: handoff-to-new-session
description: Prepare a handoff. Launch a successor only on explicit request.
disable-model-invocation: true
---

# Hand off one outcome

Keep working here if the next step fits. A long context, a break or a request for status alone does not warrant a new process. Check existing sessions for an owner first. If the user only wants a prompt or brief, provide it and stop.

Write a short Markdown brief in an approved durable local directory outside version control. Avoid a directory that disappears with this session. Include the outcome and test for success, current state (local, preview, live), exact branch and checkout, evidence and links, decisions already made, other work to leave alone, permissions and first action. Include a verified local copy when a link is account-specific. Never copy secrets or private customer material.

If explicitly asked to start a new session, use the Claude Code helper once from the trusted repo, passing a unique name and an existing file.

    python3 "${CLAUDE_SKILL_DIR}/scripts/start-session.py" --name "<name>" --brief "<file>"

It uses the active account and normal Claude permissions. Use `--account` only for an explicitly requested account. It starts in the main checkout. Put the intended working directory in the brief, especially when using a linked checkout.

Check the ID and state. If the command timed out or the session cannot be identified, inspect `claude agents --json` before doing anything else. Never relaunch blindly. A listed process is only evidence it started. Confirm it read the brief and began the task before declaring ownership transferred. Report its name, how to resume, and whether the original conversation can close. If it is waiting, name the exact blocker.
