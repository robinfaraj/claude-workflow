# Sorting a message

Read what the person SAID against what the assistant had just done (`after`). Most messages are instructions, questions or go-aheads: leave them out. Keep only these kinds.

## taste
A correction or verdict about how something should look, read, move, wait, behave or be decided ("looks cheap", "again a spinner", "too much text", "why two buttons", "looks great, build it"). Praise counts: a verdict on what worked is as useful as one on what didn't.
- `theme`: an existing theme id from `themes.json` when the correction is the same idea, even in other words; otherwise `new:<short-slug>`. Same idea means the same thing would have prevented both.
- `title`: the idea in a few plain words ("Waiting shows real progress").
- `quote`: the person's own words, short, no customer data.
- The lesson is where the person settled, not each nudge on the way ("smaller" → "still too big" → "ok" is one hit for where it ended).

## mechanical
A mistake a machine can find in the code or the output without judgement, and that is wrong in every case: `transition: all`, a one-off spinner instead of the shared loading primitive, a raw hex colour, a screen state with no loading state, a status line in the first person. Set `always_wrong: true` only when you cannot name a case where it is right. If you can, it is taste. Set `repo` to the folder of the repo it happened in (from `project`).

## complaint
A customer's report pasted in (Slack, email, a call transcript) that something doesn't work, or the person relaying one ("X says publishing still doesn't work").
- `complaint`: `<customer> | <the job they could not do>`, in the customer's terms ("acme | ads are not live after the agent publishes them"). Reuse an existing key when it is the same job failing, however differently it is described; the point is to see that it came back.
- `customer`, `problem`, `repo` as above.
- When the message also shows what we told the customer ("fixed", "it was a misunderstanding", "not a bug"), put it in `answer` and set `proven` to true only if the person or a session had done the customer's own task on the live product and shown it.

## one-off
Specific to one screen or one piece of content with no lesson beyond it ("the headline should say Pricing"). List it with `kind: "one-off"` only when it is a correction; it is counted nowhere.

## What never goes in
Secrets, tokens, customer personal data beyond a first name and company, and anything from other people's messages except a customer's complaint in short.

# Acting on `themes.py merge`

- **add** — write the idea where it belongs: as an example under the closest value in `core.md`, or in the area file (`areas/copy.md`, `motion.md`, `waiting.md`, `stores.md`, `ads.md`, `process.md`; make one only if none fits). An example is one line: the situation, what he said, what good looks like. Then `themes.py record <theme> --layer example --entry <file>#<heading> --date <the night>`.
- **promote** — the example didn't prevent repeats. Make it a value in `core.md`: what he cares about, why, where it applies and where it doesn't, one example. If a value already says it, rewrite that value so it would have changed the outcome; don't add a second one. `record --layer value`.
- **reviewer** — prose didn't prevent repeats. Add a row to the review agents' ledger in the repo where it happened (for example `docs/qa/founder-catches.md`): what was seen, the rule, how to check it. That goes through the repo's own PR flow, so start a session for it like a check. `record --layer reviewer`.
- **check** — start a session (see nightly.md) that adds a test, lint rule or hook to `repo`. Its error message says why it matters and what good looks like. It must fail on the real past mistake before the fix. `record --layer check` once the session is started.
- **shared-cause** — start the shared-cause session (see nightly.md), then `themes.py started <key> --session <name> --date <the night>`.
- **archive** (from `prune`) — move the entry's text to `archive.md` with the date and reason, `record --layer archived`.

Keep `core.md` under its budget (`themes.py budget`). When it is over, merge two values that say the same thing or move the least-hit value's detail to its area file. A value is never just a rule: it says why, and where it flips.
