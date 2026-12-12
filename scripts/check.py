#!/usr/bin/env python3
"""Checks that keep the plugin loadable. Run in CI and before a release: python3 scripts/check.py

Fails on: an empty or invalid plugin manifest, a changelog whose newest entry is not the
manifest's version, a hooks file that isn't valid JSON, a skill or agent without a name
and description, a SKILL.md over its word budget (detail belongs in references/), and
Python scripts that don't compile. The 0.15.2 release shipped an empty plugin.json and
changelog; this is the check that would have stopped it.
"""

import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_WORD_BUDGET = 600
problems = []


def frontmatter(path):
    text = open(path).read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    fields = dict(re.findall(r"^(\w[\w-]*):\s*(.+)$", m.group(1), re.M))
    return fields, text[m.end():]


try:
    manifest = json.load(open(os.path.join(ROOT, ".claude-plugin/plugin.json")))
    version = manifest.get("version", "")
    if not manifest.get("name") or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        problems.append("plugin.json needs a name and a version like 1.2.3")
except (OSError, ValueError) as error:
    problems.append(f"plugin.json is not valid JSON ({error}); the plugin won't load")
    version = None

try:
    json.load(open(os.path.join(ROOT, ".claude-plugin/marketplace.json")))
    json.load(open(os.path.join(ROOT, "hooks/hooks.json")))
except (OSError, ValueError) as error:
    problems.append(f"marketplace.json or hooks.json is not valid JSON ({error})")

changelog = open(os.path.join(ROOT, "CHANGELOG.md")).read() if os.path.exists(os.path.join(ROOT, "CHANGELOG.md")) else ""
top = re.search(r"^## (\S+)", changelog, re.M)
if not top:
    problems.append("CHANGELOG.md has no entries; it must start with the current version")
elif version and top.group(1) != version:
    problems.append(f"CHANGELOG.md's newest entry is {top.group(1)} but plugin.json says {version}")

for path in sorted(glob.glob(os.path.join(ROOT, "skills/*/SKILL.md")) + glob.glob(os.path.join(ROOT, "agents/*.md"))):
    fields, body = frontmatter(path)
    rel = os.path.relpath(path, ROOT)
    if not fields.get("name") or not fields.get("description"):
        problems.append(f"{rel}: needs name and description in its frontmatter, or it never loads")
    if len(fields.get("description", "")) > 1536:
        problems.append(f"{rel}: description over 1,536 characters is cut off in the skill listing")
    if rel.endswith("SKILL.md") and len(body.split()) > SKILL_WORD_BUDGET:
        problems.append(f"{rel}: {len(body.split())} words; keep SKILL.md under {SKILL_WORD_BUDGET} and move detail to references/")
    for ref in re.findall(r"`(references/[\w./-]+)`", body):
        if not os.path.exists(os.path.join(os.path.dirname(path), ref)):
            problems.append(f"{rel}: points at {ref}, which doesn't exist")

for path in glob.glob(os.path.join(ROOT, "**/*.py"), recursive=True):
    try:
        compile(open(path).read(), path, "exec")
    except SyntaxError as error:
        problems.append(f"{os.path.relpath(path, ROOT)} doesn't compile: {error}")

for line in problems:
    print("FAIL", line)
print("ok" if not problems else f"{len(problems)} problem(s)")
sys.exit(1 if problems else 0)
