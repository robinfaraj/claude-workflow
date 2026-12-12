#!/usr/bin/env python3
"""The counting half of the nightly learning job: what repeats, and what to do about it.

    themes.py --store DIR merge <classified.json>   record the day's items, print today's actions
    themes.py --store DIR record <theme> --layer L --entry PATH[#anchor] [--note TEXT] [--date D]
    themes.py --store DIR started <complaint key> --session NAME [--date D]
    themes.py --store DIR prune                    entries to archive
    themes.py --store DIR budget                   exit 1 when core.md is over its word budget
    themes.py --store DIR week [--date D]          the last seven days, for the weekly summary

The judgement (is this a correction, which theme, is it wrong in every case) is made by
the model and arrives in classified.json. Everything that counts, compares dates or
decides when a theme moves to a stronger layer is here, so the thresholds are the same
every night and can be read in one place.

Layers, weakest first: none -> example (a line in an area file) -> value (core.md)
-> reviewer (a row the review agents check one by one) -> check (a test or hook that fails).
A theme moves up when it keeps coming back after its entry was written: the entry did
not prevent the repeat, so prose was the wrong layer for it.
"""

import argparse
import datetime as dt
import json
import os
import sys

LAYERS = ["none", "example", "value", "reviewer", "check"]
WINDOW_DAYS = 30          # repeats are counted inside this window
ADD_AFTER = 2             # hits before a theme gets its first written entry
PROMOTE_AFTER = 2         # hits after an example was written before it becomes a value
REVIEWER_AFTER = 3        # hits after a value was written before reviewers check it row by row
COMPLAINT_REPEAT = 2      # reports on separate days before a shared-cause session starts
COMPLAINT_QUIET_DAYS = 14 # no second session for the same complaint inside this
ARCHIVE_IDLE_DAYS = 90    # an entry nobody needed for this long leaves the profile
CORE_WORD_BUDGET = 700
MAX_SESSIONS_PER_NIGHT = 2


def load(store):
    path = os.path.join(store, "themes.json")
    if os.path.exists(path):
        with open(path) as fh:
            return json.load(fh)
    return {"themes": {}, "complaints": {}}


def save(store, data):
    path = os.path.join(store, "themes.json")
    tmp = path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(data, fh, indent=1, ensure_ascii=False, sort_keys=True)
        fh.write("\n")
    os.replace(tmp, path)


def day(text):
    return dt.date.fromisoformat(text[:10])


def hits_since(theme, since):
    return [h for h in theme["hits"] if day(h["date"]) >= since]


def theme_actions(key, theme, today):
    recent = hits_since(theme, today - dt.timedelta(days=WINDOW_DAYS))
    layer = theme.get("layer", "none")
    added = day(theme["added"]) if theme.get("added") else None
    after = [h for h in theme["hits"] if added and day(h["date"]) > added]
    if theme["kind"] == "mechanical" and theme.get("always_wrong") and layer != "check":
        return {"action": "check", "theme": key, "why": f"wrong in every case, seen {len(theme['hits'])}x"}
    if theme["kind"] != "taste":
        return None
    if layer == "none" and len(recent) >= ADD_AFTER:
        return {"action": "add", "theme": key, "why": f"{len(recent)} corrections in {WINDOW_DAYS} days, nothing written yet"}
    if layer == "example" and len(after) >= PROMOTE_AFTER:
        return {"action": "promote", "theme": key, "why": f"came back {len(after)}x after the example was written on {theme['added']}"}
    if layer == "value" and len(after) >= REVIEWER_AFTER:
        return {"action": "reviewer", "theme": key, "why": f"came back {len(after)}x after the value was written on {theme['added']}"}
    return None


def complaint_action(key, complaint, today):
    days = sorted({r["date"][:10] for r in complaint["reports"]})
    if len(days) < COMPLAINT_REPEAT:
        return None
    started = complaint.get("session_started")
    if started and (today - day(started)).days < COMPLAINT_QUIET_DAYS:
        return None
    return {"action": "shared-cause", "complaint": key,
            "why": f"{complaint['customer']} reported it on {len(days)} days: {', '.join(days)}"}


def merge(store, classified_path):
    data = load(store)
    with open(classified_path) as fh:
        classified = json.load(fh)
    today = day(classified["date"])
    inbox = {}
    if classified.get("inbox") and os.path.exists(classified["inbox"]):
        with open(classified["inbox"]) as fh:
            inbox = {row["id"]: row for row in map(json.loads, fh)}
    for item in classified.get("items", []):
        item = {**{k: v for k, v in inbox.get(item.get("id"), {}).items() if k in ("at", "session")}, **item}
        hit = {"date": item.get("at", classified["date"])[:10], "msg": item.get("id"),
               "session": item.get("session"), "quote": item.get("quote", "")[:240]}
        kind = item.get("kind")
        if kind == "complaint":
            key = item.get("complaint")
            if not key:
                print(f"skipped a complaint without a key: {item.get('id')}", file=sys.stderr)
                continue
            entry = data["complaints"].setdefault(key, {
                "customer": item.get("customer", "?"), "problem": item.get("problem", key),
                "repo": item.get("repo"), "reports": [], "answers": [], "session_started": None})
            if hit["msg"] not in {r["msg"] for r in entry["reports"]}:
                entry["reports"].append(hit)
            if item.get("answer") and hit["msg"] not in {a.get("msg") for a in entry["answers"]}:
                entry["answers"].append({"date": hit["date"], "msg": hit["msg"], "answer": item["answer"][:300],
                                         "proven": bool(item.get("proven"))})
            continue
        if kind not in ("taste", "mechanical"):
            continue
        key = item.get("theme")
        if not key:
            print(f"skipped a {kind} item without a theme: {item.get('id')}", file=sys.stderr)
            continue
        theme = data["themes"].setdefault(key, {
            "title": item.get("title", key), "kind": kind, "layer": "none",
            "entry": None, "added": None, "hits": [], "always_wrong": False, "repo": None})
        theme["always_wrong"] = theme["always_wrong"] or bool(item.get("always_wrong"))
        theme["repo"] = theme.get("repo") or item.get("repo")
        if hit["msg"] not in {h["msg"] for h in theme["hits"]}:
            theme["hits"].append(hit)
    actions = []
    for key, theme in sorted(data["themes"].items()):
        found = theme_actions(key, theme, today)
        if found:
            actions.append(found)
    for key, complaint in sorted(data["complaints"].items()):
        found = complaint_action(key, complaint, today)
        if found:
            actions.append(found)
    # Complaints first: a customer waiting outranks a missing lint.
    actions.sort(key=lambda a: a["action"] != "shared-cause")
    sessions = [a for a in actions if a["action"] in ("check", "reviewer", "shared-cause")]
    for extra in sessions[MAX_SESSIONS_PER_NIGHT:]:
        extra["deferred"] = "over tonight's session cap; it is offered again tomorrow"
    save(store, data)
    print(json.dumps({"date": classified["date"], "actions": actions}, indent=1, ensure_ascii=False))


def record(store, key, layer, entry, note, when):
    data = load(store)
    theme = data["themes"].get(key)
    if not theme:
        sys.exit(f"no theme {key!r}")
    if layer not in LAYERS and layer != "archived":
        sys.exit(f"layer must be one of {LAYERS + ['archived']}")
    theme.update({"layer": layer, "entry": entry, "added": when.isoformat()})
    if note:
        theme.setdefault("notes", []).append(f"{when}: {note}")
    save(store, data)
    print(f"{key}: {layer} at {entry}")


def started(store, key, session, when):
    data = load(store)
    complaint = data["complaints"].get(key)
    if not complaint:
        sys.exit(f"no complaint {key!r}")
    complaint["session_started"] = when.isoformat()
    complaint.setdefault("sessions", []).append(session)
    save(store, data)
    print(f"{key}: session {session}")


def prune(store, today):
    data = load(store)
    out = []
    for key, theme in sorted(data["themes"].items()):
        if theme.get("layer") in ("example", "value") and theme.get("added"):
            last = max([day(h["date"]) for h in theme["hits"]] + [day(theme["added"])])
            if (today - last).days >= ARCHIVE_IDLE_DAYS:
                out.append({"action": "archive", "theme": key, "entry": theme["entry"],
                            "why": f"not needed since {last}"})
    print(json.dumps(out, indent=1, ensure_ascii=False))


def budget(store):
    path = os.path.join(store, "core.md")
    words = len(open(path).read().split()) if os.path.exists(path) else 0
    print(f"core.md: {words} words, budget {CORE_WORD_BUDGET}")
    return 1 if words > CORE_WORD_BUDGET else 0


def week(store, today):
    data = load(store)
    since = today - dt.timedelta(days=6)
    rows = []
    for key, theme in data["themes"].items():
        n = len([h for h in theme["hits"] if since <= day(h["date"]) <= today])
        if n:
            rows.append({"theme": key, "title": theme["title"], "hits": n, "layer": theme.get("layer")})
    rows.sort(key=lambda r: -r["hits"])
    complaints = [{"complaint": k, "customer": c["customer"], "reports": len(c["reports"]),
                   "session": c.get("session_started")} for k, c in data["complaints"].items()
                  if any(since <= day(r["date"]) <= today for r in c["reports"])]
    print(json.dumps({"from": str(since), "to": str(today), "themes": rows, "complaints": complaints},
                     indent=1, ensure_ascii=False))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--store", default=os.path.expanduser("~/.claude/taste"))
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("merge"); m.add_argument("classified")
    r = sub.add_parser("record"); r.add_argument("theme"); r.add_argument("--layer", required=True)
    r.add_argument("--entry", required=True); r.add_argument("--note")
    r.add_argument("--date", help="the night being learned from (default today)")
    s = sub.add_parser("started"); s.add_argument("complaint"); s.add_argument("--session", required=True)
    s.add_argument("--date", help="the night being learned from (default today)")
    p = sub.add_parser("prune"); p.add_argument("--date")
    sub.add_parser("budget")
    w = sub.add_parser("week"); w.add_argument("--date")
    args = ap.parse_args()
    today = lambda: dt.date.fromisoformat(args.date) if getattr(args, "date", None) else dt.date.today()
    if args.cmd == "merge":
        merge(args.store, args.classified)
    elif args.cmd == "record":
        record(args.store, args.theme, args.layer, args.entry, args.note, today())
    elif args.cmd == "started":
        started(args.store, args.complaint, args.session, today())
    elif args.cmd == "prune":
        prune(args.store, today())
    elif args.cmd == "budget":
        return budget(args.store)
    elif args.cmd == "week":
        week(args.store, today())
    return 0


if __name__ == "__main__":
    sys.exit(main())
