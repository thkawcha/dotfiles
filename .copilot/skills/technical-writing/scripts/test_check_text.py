#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Offline tests for check_text.py."""

from __future__ import annotations

import unittest

from check_text import analyze


class CheckTextTest(unittest.TestCase):
    def test_pr_warns_on_validation_style_sections(self) -> None:
        for heading in ("Validation", "Testing", "Tests", "Test plan"):
            report = analyze(f"### [What]\n\nAdd retries.\n\n### {heading}\n\n- passed\n", "pr")
            self.assertIn(f"remove section: {heading}", report["warnings"])
        clean = analyze("### [What]\n\nAdd retries.\n\n### [How]\n\nUse a queue.\n", "pr")
        self.assertEqual(clean["warnings"], [])

    def test_code_blocks_and_comments_do_not_count(self) -> None:
        text = "Fix it.\n\n```\nlots of code words here and here\n```\n<!-- hint words -->\n"
        self.assertEqual(analyze(text, "generic")["words"], 2)

    def test_flags_over_budget_filler_long_sentences_and_empty_sections(self) -> None:
        long_sentence = " ".join(["word"] * 65) + "."
        text = f"## What\n\nIn order to fix it. {long_sentence}\n\n## Why\n\n## How\n\nDone.\n"
        report = analyze(text, "review-comment", None)
        self.assertEqual(report["empty_sections"], ["Why"])
        self.assertIn("in order to", report["filler"])
        self.assertEqual(len(report["long_sentences"]), 1)
        self.assertTrue(any(w.startswith("words") for w in report["warnings"]))

    def test_heading_with_nested_content_is_not_empty(self) -> None:
        text = "## Design\n\n### Option A\n\nUse a queue.\n"
        self.assertEqual(analyze(text, "doc")["empty_sections"], [])

    def test_title_budget(self) -> None:
        report = analyze("Body.", "pr", "x" * 73)
        self.assertIn("title 73 chars > budget 72", report["warnings"])

    def test_design_doc_requires_short_tldr(self) -> None:
        self.assertIn("missing section: tl;dr", analyze("## Design\n\nText.\n", "design-doc")["warnings"])
        long_tldr = "## TL;DR\n\n" + " ".join(["word"] * 151) + "\n"
        self.assertIn("TL;DR words 151 > budget 150", analyze(long_tldr, "design-doc")["warnings"])

    def test_review_summary_line_budget(self) -> None:
        report = analyze("one\ntwo\nthree\nfour\n", "review-summary")
        self.assertIn("lines 4 > budget 3", report["warnings"])


if __name__ == "__main__":
    unittest.main()
