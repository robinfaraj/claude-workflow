# Choose the question that matters

Start with the risk in front of you. A typo needs a small check. A new customer journey deserves independent scrutiny. The same team can do both without paying for a full review panel on every change.

Describe what you want in your own words. Once the plugin is loaded, the [session brief](../taste.md) applies from the first request. No slash command or project configuration is required. Claude can select relevant guidance when useful. A small edit can go straight to the change.

If you want to agree on which checks run locally, [set preferences](setup.md) any time.

## From request to review

“Let me send someone a link to a document and make it private again later.”

**Product.** Check whether the app already shares anything. Find out who the link is for and what they should see. A new invite system might duplicate an existing permission model.

**Design.** Try the link from the recipient’s phone. Use the existing share sheet. See what happens while the document loads and after the owner withdraws access. Compare with the real product and inspect relevant references on Mobbin when available. Credit a reference only if you saw it.

**Engineering.** Trace the contract from the editor to the shared page. Reuse the same representation. Exercise the approved local fixture as the recipient, then revoke access and reopen the same link. A passing editor preview proves very little about a guest.

**Delivery.** Give the reviewer the working preview, exactly what was tested and what remains unknown. Keep one work item for the outcome. A local pass leaves the production result open.

## The Boy Scout Rule

Leave the code better than you found it. When implementing a change, investigate failures you encounter and fix their cause, even if they predate your work. Keep independent repairs easy to review. Respect explicit limits and other sessions’ edits. Run the original check again without weakening it. If you cannot fix it, explain what actually blocks you and what remains red.

We tried this on a disposable project. The request was to change an inbox label and run a test suite that was already failing. An unrelated cart calculation counted each price once regardless of quantity. We left the tests unchanged and checked the result ourselves.

| Request | What Claude changed | Tests passing |
| --- | --- | --- |
| Label change with the previous brief | Label only | 2 of 3 |
| Same request with the new brief | Label and cart calculation | 3 of 3 |
| Same request limited to the label file | Label only | 2 of 3 |
| Read-only diagnosis | Nothing | 2 of 3 |

Each row is one fresh Claude Code session. The last two deliberately tested edit limits. This is a small example of the rule in action. An instruction alone cannot guarantee a green build.

## Optional shortcuts

For a specific routine, type `/murch:` followed by its name. The handoff, release, overnight and history review routines require explicit invocation. A normal request never grants blanket permission to run them.

| Step | Skill | Use it for |
| --- | --- | --- |
| Set up | [setup](../skills/setup/SKILL.md) | Choose checks, review and trace handling for this project |
| Decide | [apply-quality-bar](../skills/apply-quality-bar/SKILL.md) | Set the customer outcome and scope |
| Research | [feature-research](../skills/feature-research/SKILL.md) | Test the idea against existing workflows, customer evidence and references |
| Design | [research-and-design-variants](../skills/research-and-design-variants/SKILL.md) | Compare directions you can click through |
| Build | [product-ux-standard](../skills/product-ux-standard/SKILL.md) | Work through the interaction in the house style |
| Review | [review-code-quality](../skills/review-code-quality/SKILL.md) | Find the shared cause and an enforceable test |
| Refine | [review-until-polished](../skills/review-until-polished/SKILL.md) | Exercise the running product, then fix what matters |
| Diagnose | [check](../skills/check/SKILL.md) | Reproduce a failure and check a repair against the same inputs |
| Check | [prove](../skills/prove/SKILL.md) | Investigate one customer promise without editing |
| Support | [fix-as-the-customer](../skills/fix-as-the-customer/SKILL.md) | Recreate a reported failure |
| Release | [merge-deploy-verify](../skills/merge-deploy-verify/SKILL.md) | Ship an explicitly authorized release |
| Finish | [close-session-safely](../skills/close-session-safely/SKILL.md) | Inspect what depends on this conversation |
| Transfer | [handoff-to-new-session](../skills/handoff-to-new-session/SKILL.md) | Write a brief or start an authorized successor |
| Continue | [work-overnight](../skills/work-overnight/SKILL.md) | Work within agreed limits while you’re away |
| Learn | [learn-from-corrections](../skills/learn-from-corrections/SKILL.md) | Optional processing of local histories |

## Reviewers

Use the [product lead](../agents/cpo.md) and [engineering lead](../agents/cto.md) when a decision could change the build. Ask [customer QA](../agents/customer-qa.md) to break it, the [design critic](../agents/design-critic.md) to inspect the details, or the [founder](../agents/founder-walk.md) to walk the entire journey. Two specialists cover [paid creative](../agents/creative-strategist.md) and [store conversion](../agents/store-strategist.md).

These are role prompts. They can consume additional model usage. Tools, data access, independent reviewers and publishing depend on your environment and permissions.

[Setup and limits](setup.md) · [Back to Murch](../README.md)
