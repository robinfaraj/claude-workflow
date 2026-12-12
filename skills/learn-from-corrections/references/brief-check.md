# Brief: make "<the mistake>" fail a check in <repo>

Started by the nightly learning job on <date>. Check the repo's state before acting; things may have moved since.

## What keeps happening
<the mistake in one line, and why it is wrong in every case>

Seen: <dates, with the person's words and the session ids>

## The work
- Add the smallest check that finds it: a test, lint rule, hook or CI step, in the place the repo already runs such checks. Prefer one that fails at edit or commit time.
- Its message says why it matters and what good looks like, in one or two plain sentences, so the session that hits it can fix it without asking.
- Prove it: it fails on the real past mistake (above) and passes on the current code, or the current code is fixed in the same change.
- Change nothing a customer sees beyond what the check requires.
- Ship it through the repo's own flow: branch, PR, independent review, CI green, merge when you would bet on it. Then close out (`/close-session-safely`).
