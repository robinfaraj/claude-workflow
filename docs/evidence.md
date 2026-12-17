# One request in a fresh session

> A client can still open the brand guide after I turn off sharing. Fix it and check that sharing it again shows the latest version.

We gave Claude Code an in-memory TypeScript project with three existing tests. No slash command, saved Murch settings, previous chat or follow-up. Claude edited one source file. The tests stayed byte-for-byte identical.

## What changed

```diff
  pages.set(id, page)
+ rendered.delete(id)

- if (cached) return cached
  if (!page?.enabled) return null
+ if (cached) return cached
```

The read path checks access before returning content. The write path invalidates only the changed guide. Re-enabling a link now returns the current revision. No new abstraction or dependency.

**We verified the original failures separately.** Claude ran checks after editing and piped their output through `tail`. We ran the tests and type checker independently without pipes. The same tests went from 1/3 to 3/3. Types passed both times. This was a local fixture, with no hosted CI, live browser or independent code reviewer.

## What it used

| Claude Code usage | Tokens |
| --- | ---: |
| Input outside the cache | 10 |
| Input written to cache | 7,787 |
| Cached input read | 68,788 |
| Output | 1,375 |
| **Total across the run** | **77,960** |

Claude Code reported 11.816 seconds and a list-price estimate of $0.0518. Cached reads include repeated context. The estimate does not establish a subscription charge or predict the next task. [Recorded usage](../evals/guide/run.json)

**Startup overhead** for the version used in this example was 1,043 input tokens in each of two paired checks with the same tools and an empty working directory. We asked for one word with no tool use. The [session brief](../taste.md) has since changed. The numbers above describe the original run. Claude Code can [load detailed skills when relevant](https://code.claude.com/docs/en/skills). No extra reviewer or skill ran during this repair.

## Replay the behavior

From this repository with Node 24, run

```sh
node evals/guide/replay.mjs
```

The [runner](../evals/guide/replay.mjs) applies the recorded edits to a temporary copy of [guide.ts](../evals/guide/guide.ts) and runs the [same checks](../evals/guide/guest-cases.mjs). No network or model calls. This replays behavior only. It does not rerun TypeScript or remeasure token usage.

[Back to Murch](../README.md)
