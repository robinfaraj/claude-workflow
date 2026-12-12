---
name: product-ux-standard
description: The product and UX bar for any app UI the founders build (the product, Postel and the rest). Use whenever building, changing or reviewing an app screen, flow, state, component or its copy: new pages, loading and waiting, first run and imports, empty and error states, motion, notices and toasts, dashboards, onboarding, or when someone asks for "world class", "Linear-level" or "really well done" UI/UX. Load it before writing UI code, not after.
---

# Product & UX standard

The bar is what Linear's and Apple's teams would ship: calm, dense, honest, fast. The founders notice everything and hate AI slop, vibe-coded UI, process narration and homework buttons. Decide product and UX details yourself; don't hand them micro-decisions.

## The bar
- Look up 3–5 comparable screens on Mobbin (say so if it is unavailable) and the world's best at that moment, consumer apps too; cite what you took in a short "What I checked" list.
- Roleplay the whole job from the app's home, never one row in isolation. Don't bolt a section onto a long page; restructure.
- Every state gets a next step in place: success, waiting, refused, failed, empty, expired, no permission, offline, double press, stale, two people, phone. Limits show their value and can be lifted with one deliberate yes.
- Use the shared primitives for loading, empty, error, saving and transitions, never one-off markup. New UI borrows its shapes from the surface beside it.
- An approved mockup is the spec: list every difference from it as fixed, approved or follow-up.
- Familiar in how it works, special in how it feels (Jakob's law first). Delight only where something real earned it, made for that moment, small and once. Nothing cheap, generic or vibe-coded.
- Agents' work shows in a live canvas beside the conversation, not as PNG links or new tabs.

## Copy
- Plain words a person would say to a colleague; buttons say what happens. No jargon, internal names, clever or figurative lines, eyebrows, "not X but Y".
- Product surfaces have no narrator: no first-person AI in status lines, empty states or errors; name the agent in the third person only for a step it performs.
- Conventional CTA wording; state the saving, not the arithmetic. Game mechanics only where something real backs them.

## The details pass (every feature, without being asked)
Answer each, or say in one line why it doesn't apply, and list them as "Details covered" in the plan:
1. Can it be instant? Fix the engineering before designing a wait.
2. Can the user leave? Anything over ~10 s runs on the server and survives reloads, a second tab, coming back.
3. How do they learn it's done when they're elsewhere? A count, a quiet toast with Open; no modal.
4. What real thing fills the wait? The actual material as it progresses; never jokes, tips or fake bars.
5. Where did this come from? Every generated thing shows its source.
6. Every state designed, including a user who isn't the founder.
7. What does it cost in AI calls?
8. One crafted moment where something real happens.
9. What's next? One click, and every message says what happens now.

## Detail, when that work comes up
Read only the file the task needs:
- `references/waiting.md`: honesty over theatre, response-time rules, first run and imports, refresh and switching.
- `references/errors.md`: retry, whose fault, what to do, no dead ends.
- `references/motion.md`: what moves, how long, reduced motion, checking mid-transition.
- `references/states-and-data.md`: empty states, dashboards and lists.
- `references/copy.md`: house copy rules beyond the above.
- `references/first-session.md`: onboarding and setup, the magic moment, no blank number fields.
- `references/visual-craft-postel.md`: Postel's shell tokens and shapes.
- `references/review-loop.md`: fixture states, screenshots, independent review before showing.
- `references/vocabulary.md`: the professional names (labor illusion, peak-end…) to name a decision.
- `references/sources.md`: the research behind all of it.
