#!/usr/bin/env python3
"""PreToolUse hook: a message that tells someone it is fixed must link the proof.

Matches Slack (and similar) send, draft and schedule tools. When the text claims a
fix ("fixed", "works now", "is live", "resolved", "behoben", "funktioniert jetzt"...)
and carries no link, the call is refused (any link passes: the hook can't tell a
recording from another page, so it is a reminder at the moment of sending, not a proof check) with the reason, so the session either links
the recording of the customer's task done on the live product, or says honestly what
is still unproven. Internal notes that only mention a fix in passing pass when they
carry a link (a PR, a run) too. Never fails the tool on its own errors.
"""

import json
import os
import re
import sys

# Wording taken from real replies that told a customer it worked before anyone had
# done their task: "a refresh should show them on", "one press and they go live",
# "this was a small bug on our side", "sorry for the confusion".
CLAIM = re.compile(
    r"\b((is|are|got|been|we|i'?ve|i|we'?ve|it'?s|now) fixed(?! (at|price|fee|rate|term|amount))|fixed (it|now|this|that)|fix is (out|live|in)|"
    r"works now|working now|it works|now works|should be (good|fine|ok|working)( now)?|"
    r"(it'?s|is|are|now|go|goes|went) live|live now|shipped|deployed|resolved|sorted( now)?|all good now|"
    r"try (it )?again|should (now )?(show|work|appear)|"
    r"(was|is) a (small |tiny |little )?(bug|glitch|issue) on our (side|end)|"
    r"(a |the )?misunderstanding|sorry for the confusion|not a bug|won'?t happen again|"
    r"behoben|gefixt|repariert|erledigt|funktioniert (jetzt|wieder)|klappt (jetzt|wieder)|läuft wieder|ist live|geht jetzt)\b",
    re.I)
LINK = re.compile(r"https?://|<https?:|\.(mp4|mov|gif|webm|png)\b", re.I)


def text_of(tool_input):
    parts = []
    for key in ("message", "text", "markdown_text", "content", "body", "draft"):
        value = tool_input.get(key)
        if isinstance(value, str):
            parts.append(value)
    return "\n".join(parts)


def main():
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return 0
    if os.environ.get("LEARN_WEEKLY") == "1":  # the learning job's weekly note to its own owner
        return 0
    tool_input = event.get("tool_input")
    text = text_of(tool_input if isinstance(tool_input, dict) else {})
    if not text or not CLAIM.search(text) or LINK.search(text):
        return 0
    reason = (
        "This message tells someone it is fixed or live, with no link to the proof. "
        "Fixed means a fresh agent did the customer's own task on the live product, on their kind "
        "of device and role, and recorded it (see the fix-as-the-customer skill). Link that recording, "
        "or say what is done and what is still unproven, e.g. 'We've shipped a change and I'm checking "
        "it on an account set up like yours; you'll hear from me by 4pm.'")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                             "permissionDecision": "deny",
                                             "permissionDecisionReason": reason}}))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:  # a broken hook must never block a message on its own fault
        print(f"claim-check: {error}", file=sys.stderr)
        sys.exit(0)
