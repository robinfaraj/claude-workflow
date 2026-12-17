---
name: review-code-quality
description: Audit maintainability, duplication or architecture when a code review is requested.
---

# Codebase audit

Scope: $ARGUMENTS (default: the area this session has been working in)

## Rules for the whole audit
- Prefer deleting over simplifying, simplifying over optimizing, optimizing over automating.
- Do not remove features. Before removing or rewriting anything, read the commits that added it to learn why it exists.
- Evidence over opinion. Reading code finds dead weight; logs find the real bugs.
- Change nothing in step 1 to 5. Report first, then fix what the user agrees to, in small PRs.

## 1. Evidence
Check what production says before judging the code: error tracking (Sentry), logs (Axiom or the project's own), product analytics (PostHog), and what users and teammates have reported. List the real bugs and the paths nobody uses. Say which sources you could not reach.

## 2. Read against the standard
Use the project's written standard if it has one. Otherwise: descriptive names, single-purpose files, one component per file, no duplication, outside services behind adapters, layering kept. Record each finding with file and line.

If a retry could repeat a side effect or a rollout could spread a failure, consult `references/reliability.md` for examples. Apply only what the actual contract and scale justify.

## 3. Check yourself
Answer these in writing, and retract what does not hold:
- Which of these are bugs a user would hit, and which are taste?
- Am I sure? What did I assume and not verify?
- Did this session, or an earlier Claude session, create any of the redundancy I am reporting?

## 4. Show, don't grade
- The piece of code you are proud of, and the piece next to it you would be embarrassed by.
- The newcomer hour: roleplay an engineer new to this code. Where do they get lost in the first hour? Give specific places, not a grade.

## 5. The next session is the newcomer
A fresh Claude session starts from zero, finds things by search, copies the neighbouring file and only knows the states it can see. So answer:
- What here would it copy that it should not? (Count them: hand-made versions against shared ones.)
- Which states, components or helpers exist that it would not find by searching?
- Where is there more than one obvious place for the same thing?
- What would make each recurring mistake impossible, not only documented?

## 6. Fix, in this order of preference
To stop a mistake from coming back, use the first that works:
1. a check that fails (lint rule, test, CI script),
2. a type,
3. one obvious place,
4. a good example nearby,
5. a written rule, last. Long instructions cost context in every session; a failing check costs nothing.

## Report
- **Real bugs**, with the evidence for each.
- **Delete** (with the commit that explains why it was there), **simplify**, **leave alone**.
- **Traps for the next session**, and the check, type or single place that removes each.
- **Proposed order of work**, as small PRs.
When authorized, record agreed standards in the project’s existing guide. Keep follow-ups together in the existing work item.
