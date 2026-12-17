#!/usr/bin/env python3
"""Tests for themes.py: the thresholds that move a theme or start a session. Run: python3 test_themes.py"""

import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def run(store, *args):
    out = subprocess.run([sys.executable, os.path.join(HERE, "themes.py"), "--store", store, *args],
                         capture_output=True, text=True)
    assert out.returncode in (0, 1), out.stderr
    return out.stdout


def merge(store, date, items):
    path = os.path.join(store, f"{date}.json")
    with open(path, "w") as fh:
        json.dump({"date": date, "items": items}, fh)
    return json.loads(run(store, "merge", path))["actions"]


def taste(msg, date, theme="waiting-shows-progress"):
    return {"id": msg, "at": date, "kind": "taste", "theme": theme, "title": "Waiting shows real progress", "quote": "q"}


def complaint(msg, date):
    return {"id": msg, "at": date, "kind": "complaint", "complaint": "example-account | export is empty",
            "customer": "example-account", "problem": "export is empty", "repo": "app"}


def test_taste_climbs_one_layer_at_a_time():
    with tempfile.TemporaryDirectory() as store:
        assert merge(store, "2026-12-01", [taste("a", "2026-12-01")]) == []
        acts = merge(store, "2026-12-02", [taste("b", "2026-12-02")])
        assert [a["action"] for a in acts] == ["add"]
        run(store, "record", "waiting-shows-progress", "--layer", "example", "--entry", "areas/waiting.md#x")
        data = json.load(open(os.path.join(store, "themes.json")))
        data["themes"]["waiting-shows-progress"]["added"] = "2026-12-02"
        json.dump(data, open(os.path.join(store, "themes.json"), "w"))
        assert merge(store, "2026-12-03", [taste("c", "2026-12-03")]) == []
        acts = merge(store, "2026-12-04", [taste("d", "2026-12-04")])
        assert [a["action"] for a in acts] == ["promote"], acts


def test_same_message_twice_counts_once():
    with tempfile.TemporaryDirectory() as store:
        merge(store, "2026-12-01", [taste("a", "2026-12-01")])
        assert merge(store, "2026-12-01", [taste("a", "2026-12-01")]) == []


def test_complaint_on_second_day_starts_one_session():
    with tempfile.TemporaryDirectory() as store:
        assert merge(store, "2026-12-04", [complaint("m1", "2026-12-04"), complaint("m2", "2026-12-04")]) == []
        acts = merge(store, "2026-12-07", [complaint("m3", "2026-12-07")])
        assert [a["action"] for a in acts] == ["shared-cause"], acts
        run(store, "started", "example-account | export is empty", "--session", "example-shared-cause")
        assert merge(store, "2026-12-09", [complaint("m4", "2026-12-09")]) == []


def test_mechanical_needs_always_wrong():
    with tempfile.TemporaryDirectory() as store:
        item = {"id": "x", "at": "2026-12-01", "kind": "mechanical", "theme": "no-transition-all", "title": "t"}
        assert merge(store, "2026-12-01", [item]) == []
        acts = merge(store, "2026-12-02", [{**item, "id": "y", "always_wrong": True}])
        assert [a["action"] for a in acts] == ["check"]


def test_session_cap_puts_customers_first():
    with tempfile.TemporaryDirectory() as store:
        items = [{"id": f"m{i}", "at": "2026-12-01", "kind": "mechanical", "theme": f"t{i}", "title": "t",
                  "always_wrong": True} for i in range(3)]
        merge(store, "2026-12-01", items + [complaint("c1", "2026-12-01")])
        acts = merge(store, "2026-12-02", [complaint("c2", "2026-12-02")])
        live = [a["action"] for a in acts if "deferred" not in a]
        assert live == ["shared-cause", "check"], acts
        assert len(live) == 2


def test_bad_items_are_skipped_and_answers_not_doubled():
    with tempfile.TemporaryDirectory() as store:
        c = {**complaint("m1", "2026-12-01"), "answer": "fixed", "proven": False}
        merge(store, "2026-12-01", [c, {"id": "z", "kind": "taste"}, {"id": "y"}])
        merge(store, "2026-12-01", [c])
        data = json.load(open(os.path.join(store, "themes.json")))
        assert len(data["complaints"]["example-account | export is empty"]["answers"]) == 1


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for test in tests:
        test()
        print("ok", test.__name__)
