![Murch](docs/assets/murch.webp)

<h3 align="center">One engineer. The standards of a world-class team.</h3>

<p align="center">
  <a href="docs/workflow.md">Workflow</a> ·
  <a href="docs/setup.md">Setup</a> ·
  <a href="docs/claims.md">Evals</a> ·
  <a href="LICENSE">MIT license</a>
</p>

I’m Robin, the only engineer at a venture-backed startup. In November 2026, I shipped **over 1,200 pull requests** using the workflow behind Murch.

I run several Claude Code sessions in parallel. I want to walk away and come back to interfaces that feel considered, code I’d happily maintain for years, and proof that it works for the customer.

**I built Murch to ship more work I can trust.** The Claude Code plugin guides Claude to reuse your design system, review its code and try the result as a customer.

```sh
claude plugin install flow --marketplace robinsadeghpour/murch
```

Restart Claude Code and ask for a change as usual. Project setup and slash commands are optional.

## The standard I aspire to

| Team | What I admire |
| --- | --- |
| [Linear](https://linear.app/now/behind-the-latest-design-refresh) | **Product clarity.** The sidebar recedes once you’ve found your place. |
| [Stripe](https://stripe.com/blog/idempotency) | **API design.** You can retry a payment safely after a dropped connection. |
| [Cloudflare](https://blog.cloudflare.com/code-orange-fail-small-complete/) | **Resilience.** A bad rollout can stop before it spreads. |
| [Vercel](https://vercel.com/blog/making-live-reviews-a-reality-enhanced-preview-experience) | **Fast feedback.** Teammates can comment right on the working preview. |
| [Apple](https://developer.apple.com/videos/play/wwdc2018/803/) | **Motion.** A gesture still feels natural when you reverse it halfway. |
| [Duolingo](https://blog.duolingo.com/streak-milestone-design-animation/) | **Delight.** A hard-earned milestone gets a celebration of its own. |

See how Murch applies these ideas to [design](skills/product-ux-standard/references/design-decisions.md) and [engineering](skills/review-code-quality/references/reliability.md).

## Murch in action

You send someone a link to a document. Later, you make it private. **They can still open the link.** You edit the document and share it again. Now they see the old version.

In a small demo app, **Claude Code with Murch fixed both bugs in one file** after [one prompt](docs/evidence.md). We ran the same three tests before and after the fix to check what the recipient could see.

![Before the fix, a private document still opened through its old link and sharing it again showed an outdated copy. After the fix, the link blocks access while private and shows the latest copy when shared again. A document that was never shared stayed private.](docs/assets/guest-checks.svg)

<details>
<summary><strong>See the patch</strong> · <code>guide.ts</code> · +2 −1</summary>

The app now checks permission before returning a cached document. Saving an edit clears that document’s cached copy. The type check passed. The tests and dependencies stayed unchanged.

```diff
  pages.set(id, page)
+ rendered.delete(id)

- if (cached) return cached
  if (!page?.enabled) return null
+ if (cached) return cached
```

</details>

**11.8 seconds** · **77,960 tokens** including 68,788 cached reads · **$0.052** estimated at list price

![88.2% cached reads, 10.0% other input and 1.8% output.](docs/assets/token-usage.svg)

[Replay the demo offline](docs/evidence.md) · [Recorded token usage](evals/guide/run.json)

## What changes in a normal session?

Murch starts with a [170-word brief](taste.md). Claude can load more guidance as needed. [Two earlier startup measurements](docs/evidence.md) each showed 1,043 extra input tokens.

<details>
<summary><strong>“Make checkout feel like the rest of our app.”</strong></summary>

The [design review](skills/review-until-polished/SKILL.md) starts in the running product. Reuse an existing payment sheet, match its transitions, then try the awkward moment when the keyboard is open and the card is declined. Can the customer see the error and fix it without retyping the form?

</details>

<details>
<summary><strong>“Do we need a new permissions system for this?”</strong></summary>

The [engineering review](skills/review-code-quality/SKILL.md) looks for a rule the app already uses. Trace how the editor and guest page use it, then test a case where they disagree. One shared rule can keep the next feature from reopening the same bug.

</details>

<details>
<summary><strong>“Why does this only fail in CI?”</strong></summary>

The [debugging workflow](skills/check/SKILL.md) follows the first failing step to its logs and traces. A browser trace configured for the first retry, for example, will be missing locally if retries are off. [Choose which checks](docs/setup.md) Claude can run and when it should ask.

</details>

## Acknowledgements

Thanks to poteto for [pstack](https://github.com/cursor/plugins/tree/main/pstack), Jesse Vincent for [Superpowers](https://github.com/obra/superpowers), Garry Tan for [gstack](https://github.com/garrytan/gstack) and the [BMAD community](https://github.com/bmad-code-org/BMAD-METHOD). Their work shaped how I think about building software with agents.

---

[Changelog](CHANGELOG.md) · [CI results](https://github.com/robinsadeghpour/murch/actions/workflows/check.yml) · [Report an issue](https://github.com/robinsadeghpour/murch/issues/new)
