---
name: fix-as-the-customer
description: What to do when a customer says something doesn't work, and before anyone tells a customer it is fixed. Reproduce it on their own kind of setup before replying, find the shared cause when it is the second report, and say "fixed" only after a fresh agent did their real task on the live product on their kind of device, recorded. Use when a customer report, Loom, Slack message or call transcript says a feature failed, "still doesn't work", "tried again", or when drafting a reply that says fixed, live, works now or resolved.
---

# Fix it as the customer

A customer once reported four times that publishing didn't work. Each time we answered first ("small bug, refresh", "it was a misunderstanding", "not a bug, get on a call") and reproduced later, from our own account and role. The bug was real, and on his setup it was there all along. Every rule below comes from that.

## Before anyone replies
1. **Their task, not the feature.** Write down the job they were doing, in their words ("make these ads and get them live"), with their timing (made yesterday, switched on today counts).
2. **Their setup.** Their account's real settings and data (read-only), their role (member or admin), their device (web or phone), their language. Our own workspace on an admin seat is a different product.
3. **Reproduce it, recorded.** If you can't reach their kind of setup (no write access, no member seat, no phone build), fixing that is the first job, not a reason to answer from reasoning.
4. Until it is reproduced, the reply says only that we're looking and when they'll hear back. Never "it was a misunderstanding" before their task has been done as them: when a customer can't do it, the product was unclear, and that is ours too.

## The second time
The same customer reporting the same job again means the last answer was wrong. Stop treating reports one at a time: put them all side by side, with what we answered each time and whether it was proven, and find the shared cause, an unclear screen included. (The nightly learning job starts this session by itself on the second report.)

## Saying "fixed"
Only after a fresh agent (the `customer-qa` agent, in its prove-a-fix mode) did their real task on the live product, on their kind of device and role, and the recording is linked. The reply to the customer links that recording. A hook stops a message to a customer that says fixed, live or works now without a link to the proof.

If a write can't be done for real (it would spend their money), do it on a practice account set up like theirs and say so in the reply.
