"""Local compatibility, hook and handoff tests. No real accounts or subprocess launches."""

import contextlib
import io
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text())


class PluginTests(unittest.TestCase):
    def test_existing_install_resolves(self):
        market = load(".claude-plugin/marketplace.json")
        entry, = market["plugins"]
        plugin = load(".claude-plugin/plugin.json")
        self.assertEqual(f"{entry['name']}@{market['name']}", "flow@claude-workflow")
        self.assertEqual(plugin["name"], entry["name"])
        self.assertEqual((ROOT / entry["source"]).resolve(), ROOT)
        self.assertTrue((ROOT / plugin["icon"]).is_file())
        self.assertTrue((ROOT / "skills/prove/SKILL.md").is_file())
        self.assertTrue(market["metadata"]["description"])

    def test_everyday_guidance_is_available_without_commands(self):
        for name in ("prove", "check", "product-ux-standard", "review-until-polished", "setup"):
            header = (ROOT / "skills" / name / "SKILL.md").read_text().split("---", 2)[1]
            self.assertNotIn("disable-model-invocation: true", header, name)
        for name in ("merge-deploy-verify", "handoff-to-new-session", "work-overnight", "learn-from-corrections"):
            header = (ROOT / "skills" / name / "SKILL.md").read_text().split("---", 2)[1]
            self.assertIn("disable-model-invocation: true", header, name)

    def test_published_usage_includes_cached_input(self):
        run = load("evals/guide/run.json")
        usage = run["usage"]
        total = sum(usage.values())
        self.assertEqual(total, run["total_tokens"])
        readme = (ROOT / "README.md").read_text()
        evidence = (ROOT / "docs/evidence.md").read_text()
        self.assertIn("](docs/evidence.md)", readme)
        self.assertIn(f"> {run['prompt']}", evidence.splitlines())
        self.assertIn(f"{total:,} tokens", readme)
        self.assertIn(f"{usage['cache_read_input_tokens']:,} cached reads", readme)
        self.assertIn(f"${run['estimated_usd']:.3f}", readme)
        self.assertIn(f"{run['duration_ms'] / 1000:.1f} seconds", readme)

    def test_public_guide_links_resolve(self):
        guides = [ROOT / "README.md", *ROOT.glob("docs/*.md")]
        for doc in guides:
            links = re.findall(r'\]\(([^)]+)\)|href="([^"]+)"', doc.read_text())
            for image in re.findall(r'(?:srcset|src)="([^"]+)"', doc.read_text()):
                if image.startswith("https://"):
                    continue
                self.assertTrue((doc.parent / image).is_file(), image)
            for markdown, html in links:
                dest = markdown or html
                if dest.startswith(("https://", "#")):
                    continue
                target = (doc.parent / dest.split("#")[0]).resolve()
                self.assertIn(ROOT, target.parents)
                self.assertTrue(target.is_file(), f"{doc.name} points to {dest}")

    def test_hook_checks_wording_not_link_quality(self):
        hook = runpy.run_path(str(ROOT / "hooks/claim-check.py"))
        for body, blocked in [("It works now", True), ("Still investigating", False),
                              ("It works now https://example.com", False)]:
            event = json.dumps({"tool_input": {"text": body}})
            out = io.StringIO()
            with patch.dict(os.environ, {"LEARN_WEEKLY": "0"}), patch("sys.stdin", io.StringIO(event)):
                with contextlib.redirect_stdout(out):
                    hook["main"]()
            if blocked:
                self.assertEqual(json.loads(out.getvalue())["hookSpecificOutput"]["permissionDecision"], "deny")
            else:
                self.assertEqual(out.getvalue(), "")

    def test_handoff_stays_on_requested_profile_and_keeps_permissions(self):
        with tempfile.TemporaryDirectory() as home:
            config = Path(home) / ".claude-team"
            config.mkdir()
            brief = Path(home) / "handoff.md"
            brief.write_text("Test only")
            env = {"HOME": home, "CLAUDE_CONFIG_DIR": str(config)}
            with patch.dict(os.environ, env, clear=True):
                helper = runpy.run_path(str(ROOT / "skills/handoff-to-new-session/scripts/start-session.py"))
                self.assertEqual(helper["pick_account"](None)[0], str(config))
                with self.assertRaises(SystemExit):
                    helper["pick_account"]("unknown")
                argv = ["start-session.py", "--name", "test", "--brief", str(brief)]
                with patch.object(sys, "argv", argv), patch("subprocess.run") as run:
                    run.side_effect = [
                        subprocess.CompletedProcess([], 0, stdout=""),
                        subprocess.CompletedProcess([], 0, stdout="backgrounded · abc · test", stderr=""),
                        subprocess.CompletedProcess([], 0, stdout='[{"id":"abc","state":"working"}]'),
                    ]
                    with contextlib.redirect_stdout(io.StringIO()):
                        helper["main"]()
                    launch = run.call_args_list[1]
                    self.assertEqual(launch.kwargs["env"]["CLAUDE_CONFIG_DIR"], str(config))
                    self.assertEqual(launch.args[0], ["claude", "--bg", "-n", "test", f"Read {brief} and start."])

    def test_handoff_does_not_repeat_an_uncertain_launch(self):
        with tempfile.TemporaryDirectory() as home:
            with patch.dict(os.environ, {"HOME": home}, clear=True):
                helper = runpy.run_path(str(ROOT / "skills/handoff-to-new-session/scripts/start-session.py"))
                argv = ["start-session.py", "--name", "test", "--prompt", "test"]
                with patch.object(sys, "argv", argv), patch("subprocess.run") as run:
                    run.side_effect = [
                        subprocess.CompletedProcess([], 0, stdout=""),
                        subprocess.TimeoutExpired("claude", 60),
                    ]
                    with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as failure:
                        helper["main"]()
                    self.assertEqual(failure.exception.code, 2)
                    self.assertEqual(run.call_count, 2)

    def test_mirror_label_follows_local_config(self):
        with tempfile.TemporaryDirectory() as home:
            settings = Path(home) / ".config/maxwell/config"
            settings.parent.mkdir(parents=True)
            with patch.dict(os.environ, {"HOME": home, "CLAUDE_CONFIG_DIR": home + "/.claude-lab"}):
                mirror = runpy.run_path(str(ROOT / "hooks/artifact-mirror.py"))
                self.assertEqual(mirror["account_name"](), ".claude-lab")
                settings.write_text("account = lab ~/.claude-lab\n")
                self.assertEqual(mirror["account_name"](), "lab")
