---
name: fix-as-the-customer
description: Reproduce a customer report in their environment before saying a fix works.
---

# Fix it as the customer

Reconstruct the reported job from the point where it failed. Use the same role, device, timing and relevant settings. Keep identifying details and raw messages out of code, tests, commits and recordings.

## Reproduce

Use an approved test environment and synthetic inputs. Avoid customer writes. Collect the minimum useful evidence and compare the expected result with what the user could see. Name any conditions you could not reproduce.

## Check for a shared cause

When a failure returns, compare the affected paths and look for the earliest point where they diverge from the expected behavior. Verify previous claims independently. If a fix is authorized, protect the working path with a regression test and repeat the failing action.

## Report

Separate what you reproduced locally, verified in preview and confirmed in production. For a live resolution claim, obtain independent confirmation on a representative setup when authorized. If unavailable, state the remaining uncertainty. Review and redact any supporting evidence. The message hook can flag unsupported wording, but cannot verify links. Sending a reply requires permission.
