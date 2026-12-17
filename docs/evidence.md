# How we tested the document-sharing fix

In this demo, a designer sends a client a link to a document. Making it private should block the link. Sharing it again should show the latest edits. The “brand guide” in our original prompt is a document about logos, colors and fonts.

> A client can still open the brand guide after I turn off sharing. Fix it and check that sharing it again shows the latest version.

The project stored documents in memory and already had three guest tests. We started a fresh session without saved preferences or slash commands. Claude edited one source file. The tests stayed byte-for-byte identical.

## What changed

```diff
  pages.set(id, page)
+ rendered.delete(id)

- if (cached) return cached
  if (!page?.enabled) return null
+ if (cached) return cached
```

The app kept a copy of each document so it could serve repeat visitors quickly. It used to return that copy even after the owner disabled the link. Moving the permission check ahead of the cache lookup fixed that. Clearing the cached copy on save fixed a second problem. When sharing resumed, the same link finally opened the latest revision.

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
