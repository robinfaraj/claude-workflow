![Murch](docs/assets/murch.webp)

<h3 align="center">Product engineering for Claude Code</h3>

<p align="center">
  <a href="docs/workflow.md">How it works</a> &nbsp;·&nbsp;
  <a href="docs/setup.md">Setup</a> &nbsp;·&nbsp;
  <a href="docs/claims.md">Evals</a>
</p>

**Ask Claude for a change the way you always do.** Murch helps Claude match your product’s design, keep the patch small and test the result from the customer’s side of the screen.

```sh
claude plugin install flow --marketplace robinfaraj/murch
```

Restart Claude Code. Project setup and slash commands are optional.

## Sharing was off. The link still worked.

> A client can still open the brand guide after I turn off sharing. Fix it and check that sharing it again shows the latest version.

Claude edited one TypeScript file. We ran the same three guest tests locally before and after.

![Guest tests went from one pass to three. Revoking a link now blocks access instead of showing v6. Sharing again opens v2 instead of v1. A private guide stays private.](docs/assets/guest-checks.svg)

<details>
<summary><strong>See the patch</strong> · <code>guide.ts</code> · +2 −1</summary>

The read path checks access before returning a cached page. The write path clears only the updated guide’s cache entry. Types passed with no new dependencies.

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

[Replay the fix and see the token breakdown](docs/evidence.md) · [Raw usage](evals/guide/run.json)

## What changes in a normal session?

Murch starts with a [170-word brief](taste.md). Claude can load more guidance as needed. In two paired startup checks, the plugin added [1,043 input tokens](docs/evidence.md) each time.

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
