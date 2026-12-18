# What the evidence supports

Here we tested one question. When the evidence is scattered across several files, does `/murch:prove` (then called `/flow:prove`) make Claude more likely to reach the right conclusion?

**All three approaches got six out of six right.** Murch labeled each decision consistently and used 55% fewer words than Claude with the original prompt. Adding the same reporting instruction to Claude without Murch produced the shortest answers. We saw no accuracy improvement.

![Total words over six answers. Claude 1,334. Murch 595. Claude with the brief instruction 477.](assets/answers.svg)

| Setup | Correct | Total words | Median response |
| --- | --- | --- | --- |
| Claude | 6/6 | 1,334 | 6.20 s |
| Murch | 6/6 | 595 | 4.45 s |
| Claude + reporting instruction | 6/6 | 477 | 4.48 s |

Times are individual Claude Code durations. The runs happened sequentially and the reporting control came last. The small timing difference between Murch and that control is not meaningful. These data say nothing about the time to ship a feature or how much it will cost.

## What was in the records?

| Case | Expected | Decisive observation |
| --- | --- | --- |
| Revoked access | Broken | A fresh guest visit still loaded the guide after the owner disabled sharing. |
| Draft recovery | Verified | Both revisions matched on a second device, including the save after a disconnect. |
| Live release | Unproven | A preview worked, but the only live observation came from another workspace. |
| Keyboard return | Broken | Cancel kept the user's place. Escape returned focus to the start of the page. |
| Digest delivery | Unproven | One provider receipt showed acceptance without confirming delivery. |
| Undo after sync | Verified | Undo restored the item and kept a teammate’s later edit. |

[Inspect the questions, files and expected results](../evals/claims/cases.json) · [Read all 18 responses](answers.md) · [Raw output](../evals/claims/answers.jsonl) · [Review the runner](../evals/claims/run.py)

## How we tested

On December 17, 2026, we ran Claude Code 2.1.351 with `claude-sonnet-5-5`. We wrote the six synthetic cases and expected outcomes before running them. Each trial started in a fresh directory with only that case’s three evidence files, the Read tool, restricted settings, no session history and no MCP servers. We supplied the filenames in the [exact prompts](../evals/claims/run.py). Expected answers were kept outside the directory.

1. Claude got the question and a request for a short answer with evidence.
2. Murch got the same request through [`/flow:prove`, now `/murch:prove`](../skills/prove/SKILL.md) with the local plugin loaded. We alternated which of these two ran first.
3. After seeing the length difference we added an exploratory control. We appended the skill’s reporting paragraph to plain Claude’s prompt and repeated all six cases.

We read each answer and checked the conclusion and decisive fact against the expected result. The grading was manual and unblinded. The wording of the label did not affect the grade. Word counts split on whitespace and include Markdown. Each cell has one run. Every Murch answer exceeded its 65-word target, as did every answer with just the reporting instruction.

<details>
<summary>Use the reporting instruction on its own</summary>

> Default to three short lines under 65 words total. Put the verdict and scope first. Give the decisive comparison with evidence, then the shortest way to repeat it or settle the gap. Skip tables, restatements, speculative diagnoses and extra sections unless requested. Omit sensitive data. Never invent a run, a link or an independent review.

</details>

## Where the proof ends

The inputs contained the relevant observations. This measures interpretation. It cannot tell us whether an agent would discover the right edge case, spot an awkward animation or produce a better implementation. We did not test any competing framework.

A separate [failure in our message hook](recovery.md) gives a real example of testing the next step. Both approaches spotted the contradiction when prompted. We independently reproduced the failure and verified the change offline.

## Check the numbers

This command recalculates the word counts and median durations from the saved data. It also checks both graphs and the answer log. No model or network access is needed.

```sh
python3 evals/claims/report.py --check
```

To collect a fresh sample, the first command below runs twelve metered requests on your signed-in Claude plan. The second runs six more. Use a new output file for each experiment. Rerunning the same command with the same file resumes missing trials. These live calls stay out of CI.

```sh
python3 evals/claims/run.py --live --out /tmp/murch-trial.jsonl
python3 evals/claims/run.py --live --control --out /tmp/murch-trial.jsonl
```

<details>
<summary>Earlier pilot with three export cases</summary>

An earlier [three-case test](../scripts/eval-prove.py) on Claude Code 2.1.350 supplied the exact export to inspect. All three conditions reached three correct conclusions. Plain Claude used 403 words, the first Murch prompt used 737, and a revised Murch prompt used 304. Those examples were reused while editing the instruction. They are excluded from the six-case experiment.

</details>

[Back to Murch](../README.md)
