# Changelog

## 0.16.5

- Every Claude run in the nightly job has a time limit (45 minutes for a day, 3 for sending the summary). One account's run hung for 15 minutes waiting on a connector; without a limit it would have held the lock, and every later night would have stopped at "still going". A run that timed out before changing anything hands on to the next account.

## 0.16.4

- The weekly summary reaches the person: each account is tried until one with Slack connected sends it, and a summary that no account could send is tried again every night for two weeks. The first real summary went unsent because the account that ran had no Slack.

## 0.16.3

- The catch-up counts from the day the store was made, so a store whose very first night fails still retries it.
- A Saturday counts as done only once its weekly summary is written too; a rerun of such a day writes only the summary.
- A dry run needs a date and its own store, so a replay can never mark real days as done.
- Stopping a night stops the day it is running and the Claude run under it, so the next night can't run the same day twice.

## 0.16.2

- A night the learning job could not finish is no longer lost. Each run does every day of the last week that has no log yet, oldest first, and stops at the first that fails; the failure note stays until that day is done. Before, a failed day was skipped for good, and the next quiet night deleted its note. A day with no messages now leaves a log too.

## 0.16.1

- The nightly learning job runs on the first local account that is signed in and has usage left, starting with `account` in its config. The first real night found the main account signed out and three others at their weekly limit; it now moves on instead of failing.

## 0.16.0
- `learn-from-corrections`: a nightly launchd job that learns from what the person corrects, across every local account, without anyone running it. It extracts the day's messages (secrets masked), a headless session sorts each one (wrong in every case → a check through the repo's PR flow; taste → a private taste profile; one-off → nothing), and `themes.py` counts repeats and moves a theme that keeps coming back to a stronger layer (example → value → reviewer row → failing check). Entries nobody needed for 90 days are archived. Weekly summary. The person's taste lives in a private store, never here. Replaces `/improve-workflow-commands`, which ran 0 times in 40 days.
- `fix-as-the-customer` skill and `hooks/claim-check.py`: a customer's "it doesn't work" is reproduced on their kind of setup before anyone replies; a second report of the same job starts a shared-cause session (the nightly job does it by itself); "fixed" only after a fresh agent did their real task on the live product on their kind of device, recorded. The hook refuses a Slack or email message that says fixed, live, "should show", "a misunderstanding" and the like without a link to the proof. Built from a customer who reported a publish problem four times after being told it worked; it blocks all three of the real replies he got.
- `customer-qa` has a prove-a-fix mode: be that customer on the live product, record it, "not proven" when their setup can't be reached.
- Smaller always-loaded context: `taste.md` is a one-page core (the UI and copy bar moved into `product-ux-standard`, which loads with screen work), and `product-ux-standard` is a short core with its detail in `references/` read only when that work comes up.
- `plugin.json` and this changelog are back: the 0.15.2 release emptied both. `scripts/check.py` (run in CI) now fails on an empty or invalid manifest, a changelog whose top entry isn't the manifest's version, a skill without a name and description, and scripts that don't compile.
- The nightly run has no connectors, since it reads text other people pasted; the weekly summary goes out from a second run that can only send one Slack message. A replayed day (`LEARN_DRY_RUN=1`) cannot start a session.
- A correction repeated on another day counts again; messages that a person did not type (headless runs, other agents) are left out by the log's own source fields; times are local; Slack webhooks, cloud keys, bearer tokens and passwords in URLs are masked.
- A failed night writes `FAILED` in the store, which the next session shows. A lock left by a killed run is taken over.

## 0.15.2
- `start-session` says it stayed on this account when every account is busy.

## 0.15.1
- `artifact-mirror`: a `read_artifact` refreshes the local copy. Its answer arrives as separate blocks for the summary and the page, which are now read together.

## 0.15.0
- `/handoff-to-new-session` starts the next session itself: it writes the brief, runs `scripts/start-session.py` (`claude --bg` in the repo's main checkout, on this account unless it is nearly out of room, then on the work account with the most room), checks that `claude agents` shows it running, closes this session out and says in one line where to open it. Nobody types a start command or runs a checklist before closing. `/close-session-safely` and `/work-overnight` start successors the same way.
- `hooks/artifact-mirror.py`: a local copy of every artifact a session publishes in `~/artifacts/<slug>/`, with one index, `~/artifacts/INDEX.md`, so a design approved on one account can be read from all of them. Handoffs and specs link an artifact together with its local copy (`taste.md`).

## 0.14.2
- `taste.md`: an Agents section. Research, search and reading agents run on Sonnet; builders, reviewers and the gate agents keep the default. A fresh agent with a brief is preferred over a fork, which cost about five times as much per run.

## 0.14.0
- `founder-walk` agent. It walks a whole flow in one sitting, the way a founder does after a merge, at real speed with the sound on and nothing skipped. It catches what screen-by-screen reviews miss: steps that disagree with each other, an element that doesn't belong to the screen's question, a blank field a beginner can't fill, an unfamiliar pattern, a screen whose voice or sound silently never played, a line that contradicts the answer just given, keys that leak past a limit, and a first run with no life in it. It hands back a contact sheet, a consistency table and new ledger rows.
- The founder-catches ledger (`docs/qa/founder-catches.md` in a project). When a founder catches something after the reviews passed, the session adds a row: what was seen, the rule, and how to check it. `customer-qa`, `design-critic` and `founder-walk` check every row with evidence. A rule written in a standard and never checked one by one is how these catches got through: "no blank number fields for non-experts" had been in `product-ux-standard` since 0.10.0.
- `design-critic` compares the screens of a flow side by side, not only one at a time.

## 0.13.0
- `store-strategist` agent: a D2C store operator who judges store pages on profit per visitor, not looks. Offer before page, the three-second phone test, order value from structure rather than discounts, subtract before adding, and a measurement plan before anything ships. Reads the the product library `docs/knowledge/d2c-stores/` and was calibrated blind on real stores.

## 0.12.1
- `creative-strategist`: one call per ad (would I upload it untouched?), clean direct product ads count for warm audiences, and the at-a-glance faults a brand rejects, calibrated against blind verdicts.

## 0.12.0
- `creative-strategist` agent: a persona, not a checklist. Idea first (audience, awareness stage, the thought, the move), the customer's own words, distinctive brand assets as "on brand", plain is fine and empty is not. Judges ads as a brand would, comes up with ideas, reviews ad-making systems, roleplays named experts (Schwartz, Levinger, Denney, Hott, Cooper, Common Thread, Loomer), and carries a library of the field's research so it isn't redone.

## 0.11.1
- `feature-research`: iterate with customer-qa (beginner, unusual case, expert) and design-critic in parallel until both sign off, at most three rounds, before showing anyone.

## 0.11.0
- `feature-research`: the founders' research workflow (what's live, users' words, the world's best, reuse, a clickable prototype with a "What I checked" panel, design critic before showing, what pushback means). Loads on its own; a project extends it with a skill of the same name.

## 0.10.0
- Benchmark beyond competitors: `/research-and-design-variants`, `cpo` and `taste.md` now ask for the world's best at the moment in question, consumer apps included, with the moment taken from each. Competitors set the floor, not the bar.
- Every research artifact carries a "What I checked" list. A flow is reviewed as a click-through, and UI the product already ships is reused first.
- `product-ux-standard`: "The first session" (magic moment, meet them at their level, no blank number fields for non-experts, conversation not a form, one earned peak and a designed end), and `vocabulary.md`: the professional names (labor illusion, time to value, anchoring, peak-end…) as lenses, not a checklist.
- `design-critic`: names the peak and the end of a flow, and treats "plain, reads like a template" as a finding.

## 0.9.0
- `design-critic` agent (ex-Linear senior designer): signs off the approved design before the build and the screenshots before the merge. The gate now runs it beside customer QA.
- `taste.md` is the founders' working agreement, not one person's, so a teammate's sessions read true too ("Needs a founder" instead of a name).
- From two weeks of prompts, what was still typed by hand: keep going without "go on"; read earlier research and artifacts before proposing; a craft check (cheap, generic or vibe-coded fails; delight only where earned); think of every other customer a change touches; short, plain replies that say what is live and what waits on whom; docs change with the change that makes them wrong.
- `/improve-workflow-commands`: fixed the script path and ignore scripted pings in the history.

## 0.8.0
- Role agents: `cpo` (product, Linear and Apple bar, Mobbin first), `cto` (engineering, delete or reuse first, cost, risk, proof) and `customer-qa` (roleplays real customers, breaks it, checks every number, screenshots).
- `taste.md`: the gate is the default. CPO and CTO before any non-trivial build, customer QA after, without being asked.
- `install.sh` links the agents too.

## 0.7.1
- `taste.md`: "Fit in the product before building" (where it lives, what it extends or replaces, variants when it doesn't clearly fit) and what "confident enough to merge" means.

## 0.7.0
- `taste.md`: the working agreement and the UI, copy and QA bar, loaded into every session by a SessionStart hook, so cloud sessions, Claude in Slack and other machines work to the same bar as the main laptop.
- `product-ux-standard` moved in from a single account, so `/apply-quality-bar` finds it everywhere.

## 0.6.0
- Removed `/design-moments-of-delight`: its first real test produced an overdone widget. A list of design moves gets executed as a checklist.
- `/apply-quality-bar`, `/research-and-design-variants` and `/review-until-polished` now run only when typed.

## 0.5.0
- Start from the user and the job (first principles); the level of delight is set by product and audience; overdone counts as a finding.

## 0.4.0
- UX laws as their own review lens, Jakob's law first in the bar and in variant research.

## 0.3.0
- `/design-moments-of-delight`, wired into the quality bar and the review rounds (new Feel lens, judged in motion).

## 0.2.0
- Commands renamed to say what they do, like function names.

## 0.1.0
- First version, written from three weeks of real sessions: `/apply-quality-bar`, `/research-and-design-variants`, `/review-until-polished`, `/work-overnight`, `/close-session-safely`, `/merge-deploy-verify`, `/handoff-to-new-session`.
- `/review-code-quality`, from the code-quality session of 11 Nov.
- `/improve-workflow-commands`, to keep the commands matching how the work is really done.
