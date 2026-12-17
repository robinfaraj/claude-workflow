![Murch](docs/assets/murch.webp)

<h3 align="center">Product engineering for Claude Code</h3>

**Tell Claude what you want, as usual.** Murch starts with a [170-word brief](taste.md) and loads detailed guidance as needed. Slash commands and project setup are optional.

## One request, one file changed

> A client can still open the brand guide after I turn off sharing. Fix it and check that sharing it again shows the latest version.

In a local TypeScript project, Claude fixed both failures in `guide.ts`. It checked access before returning a cached page and cleared stale content on save.

| Guest action | Before | After |
| --- | --- | --- |
| Open a revoked link | Saw the guide | Access denied |
| Reopen after sharing resumes | Old version | Latest version |
| Open a private guide | Access denied | Access denied |

**3/3 tests passed** · Types passed · +2 −1 lines · No new dependencies

<details>
<summary>See the patch</summary>

```diff
  pages.set(id, page)
+ rendered.delete(id)

- if (cached) return cached
  if (!page?.enabled) return null
+ if (cached) return cached
```

</details>

**11.8 seconds** · **77,960 tokens** including 68,788 cached reads · **$0.052** estimated at list price

[Run details, token breakdown and offline replay](docs/evidence.md)

## Install once

Run this once in your terminal.

```sh
claude plugin install flow --marketplace robinfaraj/claude-workflow
```

Restart Claude Code and work as usual. [Try one session or customize checks](docs/setup.md)
