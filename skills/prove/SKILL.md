---
name: prove
description: Verify a customer claim read-only against an independent observation. Report any proof gap.
argument-hint: "[what the customer should be able to do]"
---

# Would you put your name on it?

$ARGUMENTS

Work read-only. Use an existing disposable local fixture for actions that change state. Avoid production writes, real customer accounts, paid services, new sessions and external messages. Leave the source and Git state alone. If a necessary tool or fixture is missing, give the strongest supported partial result.

**Name the promise.** Infer one observable outcome from the request and product. With no argument, use the customer-visible change in the current diff. If the goal is ambiguous enough to change the test, ask one question. Define what you expect before looking at results.

**Find an independent witness.** Where would the effect persist or show up for the next person? Use the actual downstream record, export, fresh view or other observation the interface can't certify about itself. A code path, screenshot or green suite alone can't prove an effect it never observes.

**Try to be wrong.** First establish the ordinary case. Then change one realistic condition most likely to break the promise while leaving the surface convincing. Derive it from how this system works. Keep the two cases comparable. Run both if possible. Follow the effect to its destination. If the observation itself seems suspect, check it against a known control. Stop once you have decisive evidence.

**Give the answer first.** Choose **Broken**, **Verified** or **Unproven** for the exact scope tested. A single observed contradiction is enough to fail. Verification needs the independent result in both cases. Treat missing evidence, code-only inference and blocked execution as unproven. Distinguish a local reproduction from a live finding.

Default to three short lines under 65 words total. Put the verdict and scope first. Give the decisive comparison with evidence, then the shortest way to repeat it or settle the gap. Skip tables, restatements, speculative diagnoses and extra sections unless requested. Omit sensitive data. Never invent a run, a link or an independent review.
