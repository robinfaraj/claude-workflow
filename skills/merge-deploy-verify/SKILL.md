---
name: merge-deploy-verify
description: Merge, deploy and verify a release under explicit authorization.
disable-model-invocation: true
---

# Ship

What: $ARGUMENTS (default: the work of this session)

Follow the project's own release rules first (CLAUDE.md, a `submit`, `deploy` or `verify-app` skill). Where the project says nothing, do this:

1. **Ready?** Working tree clean, branch pushed, the project's checks pass (types, lint, tests, build). Read any `.murch/checks.md`. Match checks and review decisions to the current revision. Use `check` to investigate failures, including pre-existing ones. When edits are authorized, repair them and verify the updated revision before proceeding. Missing evidence for a required check or review keeps the release open.
2. **Merge.** Open a PR if there is none. Wait for required CI and reviews. Verify the actual results, including skipped jobs, even if merging is technically possible. Merge the way the repo does. Never push straight to a protected main, never force push.
3. **Deploy.** If merging deploys on its own, watch that deploy until it finishes. If not, run the project's deploy. Database migrations and other production writes run only if the user approved them in this session.
4. **Verify live.** Open the production URL or build and check the changed thing works: the real page or endpoint, not only a 200 on the home page. For a mobile build, confirm the build number arrived where it should.
5. **Tidy.** Update the ticket, delete the merged branch, remove your worktree.

Report in three lines: what shipped (PR link), where it is live and how you checked, and anything that did not go out. If a step fails, say which one and what state things are in now. Do not say "done" until step 4 has passed.
