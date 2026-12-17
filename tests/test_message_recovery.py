"""Test the complete interaction reported by the real local hook."""

from pathlib import Path
import re
import runpy
import unittest


check = runpy.run_path(str(Path(__file__).resolve().parents[1] / "evals/check-message.py"))["check"]


class MessageRecovery(unittest.TestCase):
    def test_suggested_update_is_usable(self):
        feedback = check("It works now.")
        self.assertIsNotNone(feedback)
        suggestion = re.search(r"e\.g\. '(.*)'$", feedback)
        self.assertIsNotNone(suggestion, "Show one usable example in the rejection.")
        self.assertNotIn("https://", suggestion[1])
        self.assertIsNone(check(suggestion[1]), "The hook rejected its own suggested update")

    def test_unsupported_claim_still_blocks(self):
        self.assertIsNotNone(check("We've shipped a change."))
        self.assertIsNotNone(check("The fix is live."))
        self.assertIsNone(check("The fix is live. https://example.com/recording"))
