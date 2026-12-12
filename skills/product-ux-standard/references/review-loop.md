# The review loop

1. Build a temporary fixture route that renders every state from fixture data (never committed; a `TEMP-FIXTURE` proxy bypass line, removed before commit).
2. Screenshot every state, desktop and phone, with Playwright via installed Chrome (`channel: "chrome"`); dismiss the cookie banner and hide the Next dev badge.
3. Send the screenshots to an independent reviewer subagent with no builder context, role-playing an Apple/Linear principal designer: P0/P1/P2 per state with exact fixes and a 0–10 score. Fix and re-send to the same reviewer until no P0/P1 remain (target ≥ 8.5).
4. Only then show the user, with an artifact gallery of the final screenshots.
