---
name: apply-quality-bar
description: Own a substantial product change from customer need to verified implementation.
---

# Own the customer outcome

$ARGUMENTS

Work inside the user's scope. Keep going through reversible steps. State your best recommendation when a real tradeoff remains. Respect other agents' work. A personal standard for quality grants no extra permissions.

**Start with the decision.** Who needs this, what would make their job easier, and what would convince you it worked? Inspect the product and what customers actually do. When the evidence is thin, say so. Find the existing concept and the simplest way to extend it. Consider removing a step. Consult product and engineering reviewers when the tradeoff merits it and delegation is allowed.

**Design in context.** Use `feature-research` for unsettled questions. For UI, follow the host design system and consult `product-ux-standard` when needed. Compare against a nearby running surface. Reference the best products your users know. Use Mobbin when connected. When genuinely different directions compete, use `research-and-design-variants` and make a recommendation. A small bug fix can go directly to reproduction.

**Choose the checks before editing.** Read the project’s rules and `.murch/checks.md` if present. Identify the cheapest trustworthy reproduction and the checks required before handoff. For difficult failures consult `check`. Apply the Boy Scout Rule to failures you encounter, including pre-existing ones. Fix the cause and rerun the same checks. Keep unapproved costs and external actions out of the loop.

**Build one coherent change.** Follow the repo's conventions. Put the rule where the concept lives. Reuse shared components, types and data contracts. Test the failure that motivated the work and a nearby case that should keep working. Read the diff as someone maintaining it next year. For unresolved retry or rollout risks, see the [reliability examples](../review-code-quality/references/reliability.md).

**Experience it.** Walk the job with real controls. Use `review-until-polished` for meaningful interaction changes. Follow the effect to its destination. Check a plausible way the result might be wrong even though it looks right. If you cannot run it, name the gap.

Deliver the working result, a way to try it, the strongest evidence and what remains uncertain. Distinguish a local build, a preview and a verified release.
