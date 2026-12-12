# Waiting, first run and refresh

- Never fake progress: no invented percentages, no bars that crawl to 99%, no artificial delays, no step checklists narrating internal work ("Fetching… Analyzing… Almost there"). Showing work only helps when the work is real and the result is good (Buell & Norton); otherwise it backfires.
- The real fix for a slow wait is usually engineering: start the work earlier (on connect, on submit), stream partial results, cache, precompute. Ask "can this be instant?" before designing a wait.
- Absent ≠ zero. Never show 0 for data that doesn't exist (a platform without views, a post not read yet). Use "—", leave the tile out, or say why in one line.

## Response-time rules (NN/g)

| Wait | What to show |
|---|---|
| < 200ms | Nothing. No spinner, no skeleton (flicker reads as broken). |
| 200ms – 2s | Keep the previous content; dim it (~60% opacity) after ~200ms and keep the dim at least ~400ms once shown (Vercel: show-delay + minimum visible time, no flicker). Pending state on the control that triggered it. Never blank the page. |
| 2 – 10s | Layout-shaped placeholder (static, no shimmer) + one specific status line ("Reading @handle's last 30 days on X…"). |
| > 10s | Same line gains an honest expectation and lets them go: "This can take a minute. You can leave; it'll be here when you're back." The work must continue server-side. |
| Minutes / queued / rate-limited | Say so with a time if known ("X is limiting requests. Resuming around 14:32."). Notify quietly when done (sidebar dot), not with a modal. |

## First run / import (the "just connected" moment)

Never a waiting screen (Duolingo: showing "Session Complete" at once while the upload ran in the background cut perceived latency 60%+ and raised DAU). Render the real page immediately; what hasn't arrived is an empty slot inside the real layout, not a separate loading screen. The rest of the app stays usable; no dead ends.

1. Start the job the moment the user connects (queue it from the connect endpoint; a page-load fallback re-requests it idempotently). Never make a first-time user wait for a cron.
2. Show the user's own identity immediately (avatar, @handle from OAuth).
3. One status line that changes only on real events: reading → "Found 42 posts. Adding up views…" → gone. At most three states.
4. Fill in real results as they land (poll every ~2s while importing, capped). Placeholders keep the final layout so nothing jumps.
5. When numbers arrive they simply land. No count-ups, confetti or reveal animation (Duolingo saves celebration for real milestones; Superhuman keeps animation minimal). The first view must read well for small or weak accounts too, without apologising.
6. Measure it: track "connected → first number seen" and recovery after errors, not raw latency (Duolingo tracked conversion through the wait, not milliseconds).
7. Return visits should show the last numbers instantly (persisted client cache) while fresh ones load.

## Refresh / switching (range, filter, tab)

- Keep previous data on screen (`placeholderData: keepPreviousData`); dim after 300ms; cancel superseded requests. No skeletons, no spinners over content.
- Long-lived data: stale-while-revalidate. A failed background refresh keeps the old data plus a quiet inline note: "Couldn't refresh · showing numbers from 10:42 · Retry".
