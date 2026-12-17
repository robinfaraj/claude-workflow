---
name: close-session-safely
description: Inspect status and dependencies when asked if this conversation can close.
---

# Can I close this?

A status question is read-only. Inspect before answering. A check must never turn into a push, a new ticket, a message, cleanup, a deploy or another session. Follow an explicit separate instruction for those actions.

- Identify what this conversation owns. Check the branch, worktrees, unsaved changes, stashes and commits against the expected remote. Distinguish other people's edits. A dirty shared checkout alone says little.
- Reconcile the original ask and outstanding promises with current evidence. If release was in scope, check the exact revision in review, CI, deployment and the actual experience. A green check on a prior commit proves nothing about the next one.
- Verify where each deliverable survives. Check links or local copies and flag stale or inaccessible work. A draft can be finished locally. Deployment only matters when it was promised.
- Check owned jobs, watchers and delegated work. Will closing interrupt them? Is there a durable record with the next action, owner and resume location? A handoff needs confirmation that the receiving session actually picked it up. A launch attempt alone is inconclusive.

Lead with **Safe to close** when the requested work is preserved and nothing depends on this conversation staying open. Independent work may still be running. Use **Keep open** for a specific dependency and **Unclear** when an essential check failed. Name the reason and the smallest way to settle it. Distinguish closing a conversation from discarding its checkout.

Use at most three lines. Give the relevant link or path. Omit the checklist and unrelated work.
