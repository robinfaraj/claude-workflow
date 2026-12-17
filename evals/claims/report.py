#!/usr/bin/env python3
"""Build the charts and answer log from the recorded replies. No model calls."""

import argparse
from collections import defaultdict
import json
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
DOCS = HERE.parents[1] / "docs"
ARMS = {
    "plain": ("Claude", "#a9a0bb"),
    "murch": ("Murch", "#c7a6ff"),
    "brief": ("Claude + brief instruction", "#9acccf"),
}


def read_trials(cases):
    ids = {case["id"] for case in cases}
    trials = defaultdict(dict)
    for line in (HERE / "answers.jsonl").read_text().splitlines():
        row = json.loads(line)
        arm, case = row["arm"], row["case"]
        if arm not in ARMS or case not in ids or case in trials[arm]:
            raise ValueError(f"Unknown or duplicate observation {arm}/{case}")
        if not row["answer"].strip() or row["duration_ms"] <= 0:
            raise ValueError(f"Invalid observation {arm}/{case}")
        trials[arm][case] = row
    if not ids or any(set(trials[arm]) != ids for arm in ARMS):
        raise ValueError("Missing paired observations")
    return trials


def chart(totals):
    rows = []
    for i, (arm, (name, color)) in enumerate(ARMS.items()):
        width = 568 * totals[arm] / max(totals.values())
        rows.append(f"""  <g transform="translate(24 {68 + i * 59})">
    <text y="0" fill="#f2edf9">{name}</text>
    <text x="568" y="0" fill="{color}" font-weight="600" text-anchor="end">{totals[arm]:,}</text>
    <rect y="11" width="568" height="11" rx="3" fill="#332d40"/>
    <rect y="11" width="{width:.2f}" height="11" rx="3" fill="{color}"/>
  </g>""")
    bars = "\n".join(rows)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="616" height="236" viewBox="0 0 616 236" role="img" aria-labelledby="title">
  <title id="title">Total words across all six product cases</title>
  <rect width="616" height="236" rx="14" fill="#15111d"/>
  <g font-family="-apple-system,BlinkMacSystemFont,Arial,sans-serif" font-size="18">
  <text x="24" y="33" font-family="ui-monospace,monospace" font-size="13" letter-spacing="1.3" fill="#c5b9d6">TOTAL WORDS ACROSS SIX REPLIES</text>
{bars}
  </g>
</svg>
"""


def answers_page(cases, trials):
    sections = [
        "# Read the answers",
        "Six synthetic cases, three approaches, one run per cell. Every setup reached the "
        "expected conclusion in all six cases. We asked Murch and the brief-only setup to stay under 65 words. All twelve replies ran long.",
        "![Each reply’s word count by case and setup. The shortest was 76 words.](assets/lengths.svg)",
        "Expand a reply to judge what the extra words bought you. The labels above the replies "
        "are our grades. The replies themselves come from the [saved output](../evals/claims/answers.jsonl). "
        "See the [method and exact prompts](claims.md).",
    ]
    for case in cases:
        sections.extend([
            "## " + case["name"], case["question"],
            f"**{case['expected']}.** {case['reason']}",
            "<details>\n<summary>Three source records</summary>\n\n" +
            "\n\n".join(f"`{name}` — {contents}" for name, contents in case["files"].items()) +
            "\n\n</details>",
        ])
        for arm, (name, _) in ARMS.items():
            reply = trials[arm][case["id"]]
            words = len(reply["answer"].split())
            seconds = reply["duration_ms"] / 1000
            sections.append(f"<details>\n<summary>{name} · {words} words · {seconds:.2f} s</summary>"
                            f"\n\n{reply['answer']}\n\n</details>")
    sections.append("[Results and limitations](claims.md) · [Back to Murch](../README.md)")
    return "\n\n".join(sections) + "\n"


def case_chart(cases, trials):
    """Use one common scale. Place target only on rows that received it."""
    maximum = max(len(row["answer"].split()) for arm in trials.values() for row in arm.values())
    step = 100 / max(maximum, 65)
    labels = ["Claude", "Murch", "Brief only"]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="618" height="340" viewBox="0 0 618 340" role="img" aria-labelledby="title">',
             '<title id="title">Words per reply. Vertical ticks mark the 65-word target given to Murch and the brief-only setup.</title>',
             '<rect width="618" height="340" rx="14" fill="#15111d"/>',
             '<g font-family="-apple-system,BlinkMacSystemFont,Arial,sans-serif" fill="#f3eefb" font-size="17">',
             '<text x="20" y="33" font-weight="600">Words per reply</text>',
             '<path d="M253 18v19" stroke="#fff" stroke-width="2"/>',
             '<text x="267" y="33" fill="#c6bfd2" font-size="16">65-word target for Murch and Brief only</text>']
    for i, (arm, (_, color)) in enumerate(ARMS.items()):
        x = 177 + i * 145
        parts.append(f'<text x="{x}" y="73" fill="{color}" font-weight="600">{labels[i]}</text>')
    for i, case in enumerate(cases):
        y = 96 + i * 41
        parts.append(f'<path d="M20 {y - 11}h578" stroke="#363040"/>')
        parts.append(f'<text x="20" y="{y + 13}" font-size="16">{case["name"]}</text>')
        for j, (arm, (_, color)) in enumerate(ARMS.items()):
            value = len(trials[arm][case["id"]]["answer"].split())
            left = 177 + j * 145
            parts.append(f'<rect x="{left}" y="{y}" width="{step * value:.2f}" height="13" rx="2" fill="{color}"/>')
            if arm != "plain":
                parts.append(f'<path d="M{left + step * 65:.2f} {y - 4}v21" stroke="white" stroke-width="2"/>')
            parts.append(f'<text x="{left + step * value + 6:.2f}" y="{y + 12}" fill="{color}" font-size="15">{value}</text>')
    return "\n".join(parts + ["</g></svg>\n"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the published graphs and answer log without writing them")
    args = parser.parse_args()
    cases = json.loads((HERE / "cases.json").read_text())
    trials = read_trials(cases)
    totals = {}
    for arm, (name, _) in ARMS.items():
        answers = trials[arm].values()
        counts = [len(row["answer"].split()) for row in answers]
        totals[arm] = sum(counts)
        seconds = median(row["duration_ms"] for row in answers) / 1000
        print(f"{name:<28} {sum(counts):4} words   median {seconds:.2f}s")
    reports = {
        "assets/answers.svg": chart(totals),
        "assets/lengths.svg": case_chart(cases, trials),
        "answers.md": answers_page(cases, trials),
    }
    for name, content in reports.items():
        path = DOCS / name
        if not args.check:
            path.write_text(content)
        elif path.read_text() != content:
            raise SystemExit(f"{name} is out of date. Run python3 evals/claims/report.py")


if __name__ == "__main__":
    main()
