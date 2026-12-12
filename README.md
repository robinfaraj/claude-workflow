# claude-workflow

A working method for Claude Code, as commands. Each one replaces something that used to be typed out by hand every time.

| Command | What it does |
|---|---|
| `/apply-quality-bar <task>` | Sets the quality bar and the way of working: decide like an owner, ground truth first, show before building, never show unpolished work. |
| `feature-research` | Loads on its own for any new feature or flow: what's true and live, users' own words, the world's best (B2C too), reuse, a clickable prototype with a "What I checked" panel, design critic before showing. |
| `/research-and-design-variants <feature>` | Research (own product, competitors, Mobbin), then three real variants in an artifact. No code yet. |
| `/review-until-polished` | Review rounds on the running thing: three kinds of user, edge cases, a design lead's eye, clarity, copy, code. Fix, repeat, up to four rounds. |
| `/merge-deploy-verify` | Merge, deploy, check the live result. Only runs when typed. |
| `/close-session-safely` | "Can I close this session?" Checks code, PRs, deploys, running tasks, promises, tickets, and cleans up. |
| `/handoff-to-new-session` | Writes a one-page brief, starts the next session on it in the background (on the account with room) and checks it runs. Nobody types a command. |
| `/work-overnight <goal>` | Unattended run: plan and blockers up front, then a morning report. |
| `/review-code-quality <area>` | Codebase review from evidence, ending in checks and types, not more rules. |
| `learn-from-corrections` | The nightly job: learns from what you correct, across every local account, by itself. See below. |
| `fix-as-the-customer` | Loads on its own when a customer says something doesn't work: reproduce on their setup first, find the shared cause on a second report, "fixed" only with a recording of their task done on live. |

## Role agents

| Agent | Role |
|---|---|
| `cpo` | Product lead, Linear and Apple bar. Customer, fit, Mobbin, every state. Verdict before building. |
| `cto` | Engineering lead, Vercel and Stripe bar. Delete or reuse first, simplest design, cost, risk, proof. |
| `customer-qa` | Independent tester. Roleplays real customers, breaks it, checks every number, screenshots. |
| `creative-strategist` | Performance creative strategist for paid-social ads. Comes up with the ideas, judges ads as a brand would, reviews ad-making systems, roleplays named experts, and carries the field's research. |
| `store-strategist` | D2C store operator and conversion strategist for Shopify stores. Audits a store, judges page changes on profit per visitor, designs offers, plans how a change is measured, roleplays named operators, and reads the the product store library. |
| `design-critic` | Ex-Linear senior designer. Signs off the design before the build and the screenshots before the merge. |
| `founder-walk` | Walks a whole flow in one sitting, as a founder does after a merge: screens that disagree, things that don't belong, questions a beginner can't answer, silent sound or voice, limits. Checks every row of the founder-catches ledger. |

The working agreement runs the CPO and CTO before any non-trivial build, then customer QA and the design critic after it (and the founder walk on any flow), without being asked.

## Always on

Installed as a plugin, `taste.md` is loaded at the start of every session by a SessionStart hook: a one-page core (how to own the work, the gate, customer reports, QA). The UI and copy bar loads with `product-ux-standard` when screen work comes up. A PreToolUse hook (`hooks/claim-check.py`) refuses a Slack or email message that tells someone it is fixed without a link to the proof. It is how a cloud session or Claude in Slack gets the same guidance as a local one. A repo turns it on for every session by listing the marketplace and plugin in its `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "claude-workflow": { "source": { "source": "github", "repo": "robinfaraj/claude-workflow" } }
  },
  "enabledPlugins": { "flow@claude-workflow": true }
}
```

## Local copies of artifacts

Each Claude account is its own organisation, so an artifact made on one account answers 403 on another. `hooks/artifact-mirror.py` keeps a local copy of every page a session publishes, in `~/artifacts/<slug>/`, and one index, `~/artifacts/INDEX.md` (title, account, project, date, session, link). An `edit_version` is replayed on the local copy when it holds that exact version; otherwise the index says "may be stale", and the next `read_artifact` of it from the owning account refreshes the copy. Turn it on once in `~/.claude/settings.json`, which every local account shares:

```json
"PostToolUse": [{
  "matcher": "mcp__claude-artifacts__(publish_version|publish_files|edit_version|db_write|read_artifact)",
  "hooks": [{ "type": "command", "command": "/usr/bin/python3 \"$HOME/projects/claude-workflow-main/hooks/artifact-mirror.py\" 2>/dev/null || true", "timeout": 15 }]
}]
```

## For a team repo

To give everyone who works in a repo the same baseline, without each person installing anything, copy this into the repo: the agents into `.claude/agents/` and `taste.md` somewhere a project SessionStart hook prints it. the product does this with `scripts/cloud/sync-flow.sh` and `scripts/cloud/session-start.sh`, which skips the print when the person already has this plugin, so nobody reads it twice.

## Install

**Your own machines** (short names like `/apply-quality-bar`, updated by `git pull`):

```bash
git clone https://github.com/robinfaraj/claude-workflow ~/projects/claude-workflow
~/projects/claude-workflow/install.sh
```

**As a plugin** (commands are then `/flow:apply-quality-bar`, `/flow:review-until-polished`, …):

```
/plugin marketplace add robinfaraj/claude-workflow
/plugin install flow@claude-workflow
```

## Improving it

It improves itself. `learn-from-corrections` runs every night from launchd (install once with `skills/learn-from-corrections/scripts/install.sh`): it reads the day's messages from every local Claude account, sorts each correction, and routes it.

- **Wrong in every case** (`transition: all`, a one-off spinner, a missing loading state): a session adds a check that fails, in the repo where it happened, through that repo's PR flow. The check's message says why and what good looks like.
- **Taste**: an example or a value in a private taste profile (`~/.claude/taste/core.md`, loaded at the start of every session by a hook `install.sh` adds to each local account; detail per area in `areas/`). Values carry their reason and where they flip, never bare rules.
- **One-off**: nothing.

Repeats are counted (`scripts/themes.py`, every threshold in one place). A theme that comes back after its entry was written moves to a stronger layer: example, value, a row the review agents check, a failing check. Entries nobody needed for 90 days are archived. A customer reporting the same job failing twice starts a session that looks for the shared cause. A weekly summary goes to you; everything is one git commit in the private store, so any of it can be reverted.

Your corrections and taste never enter this repo: it holds only the mechanism.

Every file here stays short: a skill is a SKILL.md under about 400 words with detail in `references/` that loads only when that work comes up. A line that did not change behaviour gets deleted, not explained further.
