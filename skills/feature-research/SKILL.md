---
name: feature-research
description: How the founders research and design a feature, flow or concept before it is built, written down so nobody has to prompt it again. Use for any new feature, flow, onboarding or setup step, redesign or concept, or when anyone asks to "do research", "check Mobbin", "make it world class", "find the magic moment", "click through it", "what did you check", or says a design "looks off" or "plain". A project can extend it with its own `feature-research` skill (its sources, customers and house look).
---

# Feature research

This is a workflow, not a rule list: how a founder drove a real feature from question to clickable prototype (the product' coached setup, 30 Nov 2026), so every session does the same without being told. The bar and its vocabulary are in `product-ux-standard` (its SKILL.md and its vocabulary reference). If the project has its own `feature-research` skill, read it too; it names the project's sources.

1. **What is already true.** Tickets, decision records, earlier research and artifacts, approved designs, the code. Then what actually reaches users: built is not live, so check flags, allow-lists and rollouts. Then real usage (analytics, read-only production counts) and the manual work it would replace (the team's own action logs).
2. **The users, in their own words.** Calls, support threads, chat channels, reviews. How expert they really are, and the spread: knowing the tool is not the same as knowing their own numbers. How the team helps them by hand today is often the spec. Keep quotes with who said them; run this in a background subagent.
3. **How the best do it.** Competitors set the floor, not the bar. Add the world's best at this exact moment, inside and outside the category, consumer apps included (Duolingo, Flo, Finch and Noom for onboarding; Cash App for money; Linear and Stripe for calm B2B). Search Mobbin with intent. For each: the moment you take, and what you reject.
4. **Reuse what you already ship.** Look for UI in the product that already does the job before drawing anything new. A hand-drawn copy of a shipped component looks worse.
5. **A clickable prototype of the whole flow.** One artifact, from the first screen to the result, with every button working on desktop and phone. Use real-looking data in the house look. Build one real peak (the number they never knew, the first result) and an end that says what happens next. Plain or template-looking fails as surely as overdone. Add a small prototype bar: switch user type, jump to a step, **Notes** (the evidence behind each screen) and **Research** (a "What I checked" panel listing every source, what was taken and what was rejected). Show three variants only when the direction is genuinely open.
6. **Check it before anyone sees it.** Script a click-through of every step on desktop and phone: no errors, no sideways scroll. Look at every screenshot yourself. Then iterate before showing anyone: run `customer-qa` (at least three personas from real customers: a beginner, an unusual case and an expert) and `design-critic` (with Mobbin, briefed to surpass the best rather than match them) in parallel. Fix what they rank, run them again, and stop when both sign off or after three rounds.
7. **Show it like a colleague.** The link plus a few lines: what changed, what isn't covered, and the founder's calls with a default for each.
8. **When a founder pushes back:**
   - "looks off", "plain", "lazy": change the direction, not the pixels.
   - "not only competitors": step 3 was too narrow.
   - "I need to click through": step 5 was stills.
   - "include what you checked": the Research panel was missing.

   Anything a founder had to say twice goes into this skill (or the project's own) the same day.
