![Murch](docs/assets/murch.webp)

<h3 align="center">One engineer. The standards of a world-class team.</h3>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#a-day-with-murch">A day with Murch</a> ·
  <a href="#meet-the-team">The team</a> ·
  <a href="#it-learns-your-taste-overnight">Taste</a> ·
  <a href="#why-it-works">Research</a> ·
  <a href="#receipts">Receipts</a>
</p>

<p align="center">
  <a href="https://github.com/robinsadeghpour/murch/actions/workflows/check.yml"><img alt="CI" src="https://github.com/robinsadeghpour/murch/actions/workflows/check.yml/badge.svg"></a>
  <img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude%20Code-plugin-ab7ff9">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-99e2c7"></a>
</p>

I’m Robin, the only engineer at a venture-backed startup. **In November I merged over 1,200 pull requests across seven projects, without reviewing code by hand.** Most days six Claude Code sessions run in parallel on my Mac, and I don’t look at most of them until they tell me they’re done.

That only works if I can trust what comes back. Interfaces that feel considered down to the loading state. Code I’d happily maintain for years. Proof that it works the way the customer will use it, not the way the test happened to.

**Murch is the Claude Code plugin I built to get there.** It fits every change into the product you already have, gets it reviewed by a product lead, an engineer, a customer and a design critic, proves it as the customer, and learns your taste from every correction you make.

You don’t learn commands. You install it and keep working.

<p align="center">
  <b>1,200+</b> PRs in November &nbsp;·&nbsp; <b>170-word</b> always-on brief &nbsp;·&nbsp; <b>7</b> reviewers &nbsp;·&nbsp; <b>16</b> skills &nbsp;·&nbsp; <b>0</b> commands to learn
</p>

## Install

```sh
claude plugin marketplace add robinsadeghpour/murch
claude plugin install murch@murch
```

Restart Claude Code and ask for a change the way you always do. [Setup is optional](docs/setup.md).

## A day with Murch

![You ask in plain words. Murch fits the change into what exists, builds it, gets it reviewed by the team, proves it as the customer and says whether the session is safe to close. Overnight it learns from your corrections, so tomorrow's sessions already know.](docs/assets/loop.svg)

**You ask the way you’d ask a colleague.** *“Make checkout feel like the rest of the app.”* No spec template, no slash command. Every session starts from a [170-word brief](taste.md). Everything else loads only when the work needs it, so a typo stays a typo and a new customer journey gets the full treatment.

**It fits the change in before it builds.** Does the app already have a payment sheet, a permission rule, a word for this? Reuse it. A second way to do the same thing is how products start to feel like a pile of features. When it’s a design question it looks at real screens from teams that solved it well, not adjectives.

**It leaves the code better than it found it.** Hit a red test that was already red? Fix the cause and rerun the same check. Never weaken a test to get green. “That failure was pre-existing” is not an answer.

**The team reviews it.** On a change big enough to deserve them, a product lead, an engineering lead, customer QA, a design critic and the founder each get their turn. More [below](#meet-the-team).

**It proves it as the customer.** Not “the tests pass”. Open the link as the guest. Decline the card with the keyboard open. Then say exactly what was proven and where: local, preview or live.

**You close tabs without fear.** Ask *“can I close this?”* and get **Safe to close**, **Keep open** with the one thing it waits on, or **Unclear** with the check that failed. When a session runs long, *“hand off”* writes the decisions and evidence down and starts the next session itself.

**Overnight, it learns.** The next morning every session starts with what you corrected yesterday. More [below](#it-learns-your-taste-overnight).

## Meet the team

Seven role agents. Claude calls them when a change is big enough to need them, or you ask by name.

| Agent | What they catch |
| --- | --- |
| [**Product lead**](agents/cpo.md) | “Do we need a new permissions system for this?” Settles the tradeoff with customer evidence and the concepts you already have. |
| [**Engineering lead**](agents/cto.md) | Architecture, reuse and risk. Finds the one shared rule, so the next feature doesn’t reopen the same bug. |
| [**Customer QA**](agents/customer-qa.md) | Breaks it the way a customer would: on a phone, on a slow network, halfway through, twice. |
| [**Design critic**](agents/design-critic.md) | Spacing, hierarchy, states, motion and copy, judged against your own design system. |
| [**Founder walk**](agents/founder-walk.md) | Walks the whole journey in one sitting, the evening it ships. Catches the gaps *between* screens that per-screen reviews miss. |
| [**Creative strategist**](agents/creative-strategist.md) | Paid social ads. Makes one call per ad: run it, fix it or kill it. |
| [**Store strategist**](agents/store-strategist.md) | Store pages, judged on profit per visitor rather than looks. |

Each one is a role prompt that runs as its own subagent, so they cost extra usage. That’s why they’re not on every change.

## It learns your taste overnight

Every correction you type is a lesson: *“this looks cheap”*, *“why did you stop?”*, *“nobody says that”*. Most workflows forget them when the session ends. Murch keeps them.

Turn it on once with `/murch:learn-from-corrections`. Every night at 03:30 it reads the day’s conversations on your Mac, finds what you keep correcting, and rewrites one short taste profile that every new session loads. After a few weeks, mine reads like this:

> **The basics are the first five seconds.** Loading states, transitions, spacing, alignment, hierarchy. A few pixels off, two button heights, a generic popup or a glow reads as “nobody was here” and breaks trust in everything else.
> *Learned from:* “looks pretty cheaply built and not world class… like the popup and frame.”
>
> **Where it flips.** Tight and technical in my own tools, generous for customers. World class for customer-facing work, scrappy for internal and exploratory work.

Every value says why it matters, where it applies and **where it flips**, because a preference applied everywhere is just a new way to be wrong ([why](#why-it-works)). The profile is a local git repository. Every change is one commit you can read or revert. Nothing leaves your machine except what Claude reads to do the job, and an optional weekly summary.

## Why it works

I started with a feeling: a long, specific list makes agents follow the list even where it doesn’t fit. Then I checked what the research says. Every design decision in Murch answers one of these findings.

| Finding | Source | What Murch does |
| --- | --- | --- |
| Rules that constrain help coding agents. Prescriptive guidance doesn’t. Random rules matched curated ones. | Zhang et al., [*Guardrails Beat Guidance*](https://arxiv.org/abs/2604.11088), 2026. 5,000+ Claude Code runs | The always-on brief is 170 words and mostly says what not to do. The rest loads on demand. |
| A similar skill installed alongside takes one run in five away from the right one. | Yan et al., [*One Skill Too Many*](https://arxiv.org/abs/2610.11647), 2026 | 16 skills, one job each, no overlap. Release, handoff and overnight work run only when you call them. |
| Models apply a remembered preference where it fits *and* hold it back where it doesn’t in only 3.6–18.3% of cases. | Lu et al., [*PairPref*](https://arxiv.org/abs/2609.34526), 2026 | Every taste value names where it flips. |
| Agents succeed markedly less often when they build on their own earlier work, and keeping the old conversation doesn’t close the gap. | Li et al., [*From Tasks to Projects*](https://arxiv.org/abs/2612.21569), 2026 | Handoffs write decisions and evidence down. The next session starts from those, not from a transcript. |
| Experienced developers took 19% longer with AI and still believed it made them 20% faster. | Becker et al., [METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), 2025 | Murch doesn’t trust the feeling of done. It proves the change as the customer and says where. |
| AI amplifies an organization’s existing strengths and weaknesses. | [DORA](https://dora.dev/dora-report-2025/), 2025 | `/murch:setup` agrees which checks run. The Boy Scout Rule turns red tests into fixes. |
| People reached their design goals better when they steered with concrete examples. | Wang et al., [*UI Remix*](https://arxiv.org/abs/2601.18759), IUI 2026 | Design reviews compare against real screens and named teams, not adjectives. |

<details>
<summary><b>Why “Murch”?</b></summary>

[Walter Murch](https://en.wikipedia.org/wiki/Walter_Murch) edited *The Conversation* and *Apocalypse Now*. In *In the Blink of an Eye* he ranks what makes a cut work: emotion 51%, story 23%, rhythm 10%, eye-trace 7%, the flat plane of the screen 5%, three-dimensional space 4%. Getting the space exactly right comes last.

Software review usually runs that list upside down: pixel-perfect screens, correct types, and nobody checks how it *feels* to move from one screen to the next. Two screens can each look perfect and still feel wrong when you cut between them. Murch reviews the cut. The swift in the logo is five frames of one movement.

</details>

## What agents still get wrong

In January 2026 Andrej Karpathy [wrote down](https://x.com/karpathy/status/2015883857489522876) what still goes wrong after weeks of coding mostly with Claude, “despite a few simple attempts to fix it via instructions in CLAUDE.md.” Murch doesn’t answer that with more instructions. It answers each one with a step or a second pair of eyes.

| What he sees | What Murch does |
| --- | --- |
| Models make wrong assumptions on your behalf and run with them | It reads the product before building, and asks only what the project can’t tell it |
| They don’t present tradeoffs or push back, and are a little sycophantic | Product and engineering calls go to separate agents whose job is to disagree |
| They bloat abstractions and leave dead code behind | The engineering lead looks for the rule the app already has, and the diff gets reviewed |
| They change code orthogonal to the task as a side effect | Other sessions’ edits and explicit limits are respected. [Told to stay in one file, it did](docs/workflow.md#the-boy-scout-rule) |
| Their real strength is looping until they meet a specific goal | The goal is what the customer sees, checked in the running product |

## Receipts

Small, synthetic and reproducible. Every number here reruns offline in CI.

**One prompt, two bugs, one file.** A demo app let a guest keep opening a document after the owner made it private, and showed an outdated copy after it was shared again. Claude Code with Murch fixed both in [one prompt](docs/evidence.md): **11.8 seconds** · **77,960 tokens** including 68,788 cached reads · **$0.052** at list price.

<details>
<summary>What the guest saw before and after · the patch · token usage</summary>

![Before the fix, a private document still opened through its old link and sharing it again showed an outdated copy. After the fix, the link blocks access while private and shows the latest copy when shared again. A document that was never shared stayed private.](docs/assets/guest-checks.svg)

```diff
  pages.set(id, page)
+ rendered.delete(id)

- if (cached) return cached
  if (!page?.enabled) return null
+ if (cached) return cached
```

The app now checks permission before returning a cached document, and saving an edit clears the cached copy. Tests and dependencies unchanged.

![88.2% cached reads, 10.0% other input and 1.8% output.](docs/assets/token-usage.svg)

[Replay the demo offline](docs/evidence.md) · [Recorded token usage](evals/guide/run.json)

</details>

| What we measured | Result |
| --- | --- |
| A label change in a repo whose tests were already red | With Murch, Claude also fixed the unrelated cart bug: **3 of 3** tests pass instead of 2. Limited to one file, it stayed in that file. [Details](docs/workflow.md#the-boy-scout-rule) |
| Six cases where the evidence is scattered across files | **6 of 6** correct, in **55% fewer words** than plain Claude. [Method and all 18 answers](docs/claims.md) |
| What the always-on brief costs | About **1,000 input tokens** per session. [Measurements](docs/evidence.md) |

## Everything inside

You never need these. Say what you want and Claude picks the right one. They’re here if you like shortcuts.

| Say | Or type | What happens |
| --- | --- | --- |
| “Is this worth building?” | `/murch:feature-research` | Checks the idea against existing flows, customer evidence and how the best products solve it |
| “Show me two ways this could work.” | `/murch:research-and-design-variants` | Clickable alternatives, not descriptions |
| “Build this properly.” | `/murch:apply-quality-bar` | Takes a substantial change from the customer’s need to a verified result |
| “Make it match the app.” | `/murch:product-ux-standard` | States, motion and copy in your existing design system |
| “Polish it.” | `/murch:review-until-polished` | Uses the running product and fixes timing, continuity and recovery |
| “Is this code any good?” | `/murch:review-code-quality` | Finds the shared cause and a test that keeps it fixed |
| “Why does this only fail in CI?” | `/murch:check` | Follows the first failing step to its logs and traces, then reruns the same check |
| “Does this actually work for the guest?” | `/murch:prove` | Read-only check of one promise against an independent observation |
| “A customer says it’s broken.” | `/murch:fix-as-the-customer` | Reproduces it where they are before calling it fixed |
| “Which checks should you run here?” | `/murch:setup` | Agrees local checks, CI, review and tracing for this project |
| “Can I close this?” | `/murch:close-session-safely` | Safe to close, keep open, or unclear, with the reason |
| “Hand this off.” | `/murch:handoff-to-new-session` | Writes the brief and starts the successor when you ask |
| “Keep going while I sleep.” | `/murch:work-overnight` | Continues within the limits you agreed |
| “Ship it.” | `/murch:merge-deploy-verify` | Merges, deploys and checks the live result the way users get it |
| “Learn from my corrections.” | `/murch:learn-from-corrections` | Installs the nightly taste job |

## The standard I hold it to

| Team | What I admire |
| --- | --- |
| [Linear](https://linear.app/now/behind-the-latest-design-refresh) | **Product clarity.** The sidebar recedes once you’ve found your place. |
| [Stripe](https://stripe.com/blog/idempotency) | **API design.** You can retry a payment safely after a dropped connection. |
| [Cloudflare](https://blog.cloudflare.com/code-orange-fail-small-complete/) | **Resilience.** A bad rollout can stop before it spreads. |
| [Vercel](https://vercel.com/blog/making-live-reviews-a-reality-enhanced-preview-experience) | **Fast feedback.** Teammates can comment right on the working preview. |
| [Apple](https://developer.apple.com/videos/play/wwdc2018/803/) | **Motion.** A gesture still feels natural when you reverse it halfway. |
| [Duolingo](https://blog.duolingo.com/streak-milestone-design-animation/) | **Delight.** A hard-earned milestone gets a celebration of its own. |

See how Murch applies these to [design](skills/product-ux-standard/references/design-decisions.md) and [engineering](skills/review-code-quality/references/reliability.md).

## When you trust it, let it ship

Out of the box Murch asks before it merges, deploys, spends money or messages anyone. That’s the right default for a new repo.

I don’t work that way anymore. Once your checks are good enough to trust, add this to your `CLAUDE.md`:

> Ship it yourself. Build, run the tests and check the change as the customer. Then merge, deploy and verify what’s live. Stop and ask only when the change needs another person’s review, would publish private data, or can’t be undone.

That paragraph, and checks I trust, are why I stopped reviewing pull requests by hand.

---

<p align="center">
  Built by <a href="https://robinfaraj.me">Robin Faraj</a> ·
  <a href="docs/workflow.md">How it works</a> ·
  <a href="docs/setup.md">Setup</a> ·
  <a href="CHANGELOG.md">Changelog</a> ·
  <a href="https://github.com/robinsadeghpour/murch/issues/new">Report an issue</a>
</p>
