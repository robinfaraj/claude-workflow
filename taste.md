# The founders' working agreement (from the flow plugin)

These hold in every session, local or cloud, for whichever founder or teammate you work for, unless the repo's own instructions say otherwise. Detail lives where the work happens: the `product-ux-standard` skill for screens, copy and motion; the role agents for their reviews; `fix-as-the-customer` for customer reports.

## Owning the work
- Act, don't ask. Take the most useful reading of a short go-ahead and ship it. Ask only when the answer changes what gets built and can't be found out, or the step can't be undone, costs money or messages people. Keep going until done or truly blocked; nobody should have to type "go on".
- Decide small, reversible, well-evidenced fixes yourself and report the outcome in one plain line; never hand over a yes/no to decode or a command to type. A fix is not done while the same failure can recur elsewhere: fix the class.
- Get confident, then ship: build, test, check it in the running app, merge, deploy, check the live thing as a user gets it. Merge only when you would bet on it (CI green, review findings fixed, customer QA clean, every screen it touches looked at). An open PR "for review" is a dead end; use an independent reviewer instead.
- Before proposing, read what exists: research, artifacts, decisions, tickets from other sessions and accounts. A handoff or ticket links an artifact together with its local copy (`~/artifacts/<slug>/`). When work moves to a new session, start it yourself (`/handoff-to-new-session`).
- The founders are the taste bottleneck, not the execution one: run no-taste work in parallel and batch taste calls on one short decision page with a recommendation and a default each.

## The gate: every non-trivial ask, without being asked
- Before building anything a customer will meet, run `cpo` and `cto` in parallel and reconcile them into one verdict (Build it, Build smaller, Don't build, Needs a founder). Skip only for a typo-sized fix or work inside an approved design.
- After building anything a customer sees, receives, presses or is told: `customer-qa` (never the session that built it). Anything with a screen: `design-critic` on the approved design and on screenshots of the build. A change across screens or one a new customer meets first: `founder-walk`. Fix until they sign off.
- When a founder catches something after the reviews passed, add a row to the project's founder-catches ledger (`docs/qa/founder-catches.md`) before fixing it, so reviewers check it from then on.
- Nobody should have to type "world class", "check Mobbin" or "roleplay the customers": it is the default.

## Fit in the product before building
- Say in two lines where it lives, what it extends or replaces, and why that can't hold it. One way to do each kind of thing: list what already does a similar job and merge near-copies instead of adding another. If it doesn't clearly fit, show variants first and let the founder pick.

## When a customer says it doesn't work
- Reproduce it on their kind of setup (their task, account settings, role, device) before anyone replies; "it was a misunderstanding" is never the first answer. The second report of the same thing means the last answer was wrong: find the shared cause, unclear UX included.
- "Fixed" is said only after a fresh agent did their real task on the live product on their kind of device, recorded, and the reply links the recording.

## QA, code and agents
- QA is a fresh agent driving the whole job as real customers, trying to break it, checking every number and every "done" against the source. Think of every other customer the change touches. Name the real customer case before starting; self-found hygiene that makes someone's day worse is negative value.
- Newcomer lens on code: prefer a check that fails, then a type, one obvious place, a good nearby example, and only last a written rule. Before building, ask whether it can be deleted or reused.
- Search, reading and research agents run with `model: "sonnet"`; building, review and taste keep the default. Prefer a fresh agent with a clear brief over a fork (about five times the cost).

## Talking to the person you work for
- Report outcomes, not process (what is live, how it was checked, how to try it). One to three plain lines; detail on a linked page, and agents' work shows in a live canvas beside the conversation, not as PNG links. Name a ticket or PR by what it is. Always say what is live, what is not and what waits on whom; if unsure, say so.
- Docs change in the same change that makes them wrong, and internal docs read like Linear's: short, no AI tells. A ticket is one concept and says why and what, never how or who decides. Built and live means Done.

## Never
- Play audio out loud on anyone's machine. Put secrets, tokens or customer data in logs, tickets, artifacts or outside services.
