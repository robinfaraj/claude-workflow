# Changelog

## 0.18.1

- Removed the `creative-strategist` and `store-strategist` agents. They judged one company’s paid ads and store pages and never belonged in a general workflow. Five role agents remain.

## 0.18.0

- The plugin is called `murch` and its shortcuts are `/murch:…`. Uninstall `flow@claude-workflow`, then add the `robinsadeghpour/murch` marketplace and install `murch@murch`. The old one-line install command did not work.
- The README maps the mistakes Andrej Karpathy still sees agents make to what Murch does about each, and drops the related projects list.

## 0.17.4

- The README leads with what a day with Murch looks like: the review team, the nightly taste profile, the research behind each design decision and the receipts, plus a diagram of one request moving through it.

## 0.17.3

- Murch is available under the [MIT license](LICENSE).
- The README now explains the demo app, the request and what the client saw before and after the fix.

## 0.17.2

- The Boy Scout Rule applies to implementation and repair work. Fix failures encountered during the task, including failures that predate it, and rerun the original check. Explicit limits and read-only requests still apply.

## 0.17.1

- Design and code reviews can consult short examples of real product and engineering decisions, including when a different choice fits better. The session brief stays the same.
- The README credits the people and teams behind these ideas.

## 0.17.0

- Murch works with ordinary Claude Code requests. The plugin identity remains `flow@claude-workflow`.
- Optional `/flow:setup` helps choose local checks, CI, review and debugging evidence. `/flow:check` investigates failures. Add `fix` to request a repair.
- The README includes a measured local repair and an offline replay. `/flow:prove` checks a customer promise against an independent observation.
- Session handoffs keep the current profile unless explicitly directed elsewhere. The helper uses ordinary permission checks. Check the status of background launches that may be waiting for approval.
- The message check suggests a progress update that passes its own check. The regression test resubmits that suggestion.
- The startup brief is shorter. Product and design guidance loads as needed.

## 0.16.5

- Time limits prevent a stalled classification or summary job from blocking later runs.

## 0.16.4

- The optional weekly summary retries delivery for up to two weeks when no connected profile can send it.

## 0.16.3

- The catch-up counts from the day the store was made, so a store whose very first night fails still retries it.
- A Saturday counts as done only once its weekly summary is written too; a rerun of such a day writes only the summary.
- A dry run needs a date and its own store, so a replay can never mark real days as done.
- Stopping a night stops the day it is running and the Claude run under it, so the next night can't run the same day twice.

## 0.16.2

- A night the learning job could not finish is no longer lost. Each run does every day of the last week that has no log yet, oldest first, and stops at the first that fails; the failure note stays until that day is done. Before, a failed day was skipped for good, and the next quiet night deleted its note. A day with no messages now leaves a log too.

## 0.16.1

- The optional learning job checks available signed-in profiles, starting with the configured account.

## 0.16.0

- Added an optional macOS job for learning from recurring feedback. It reads local conversation history and uses Claude for classification. Review permissions and data handling before enabling it.
- Added checks for unsupported fix claims and a workflow for reproducing reported failures.
- Moved detailed design guidance into references. Added CI validation for the plugin manifest, version, skill metadata and scripts.

## 0.15.2
- `start-session` says it stayed on this account when every account is busy.

## 0.15.1
- `artifact-mirror`: a `read_artifact` refreshes the local copy. Its answer arrives as separate blocks for the summary and the page, which are now read together.

## 0.15.0

- Added a handoff helper that verifies a background session has started. Added an optional local artifact index.

## 0.14.2

- Updated guidance for choosing an appropriate reviewer and sharing context.

## 0.14.0

- Added a review of complete user journeys and cross-screen consistency. Prior regressions inform the next review.

## 0.13.0

- Added a storefront reviewer focused on offers, mobile usability and measurement.

## 0.12.1

- Improved the review of individual ads for different audience needs.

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

- Added a design reviewer and shared guidance for concise communication and customer verification.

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

- Adjusted how design reviews and quality checks are invoked.

## 0.5.0
- Start from the user and the job (first principles); the level of delight is set by product and audience; overdone counts as a finding.

## 0.4.0
- UX laws as their own review lens, Jakob's law first in the bar and in variant research.

## 0.3.0
- `/design-moments-of-delight`, wired into the quality bar and the review rounds (new Feel lens, judged in motion).

## 0.2.0
- Commands renamed to say what they do, like function names.

## 0.1.0

- Introduced product, design, code review and session management workflows.
