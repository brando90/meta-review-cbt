#!/usr/bin/env python3
"""Deterministic unit tests for Experiment 11 (50-Page CPR Pruning & PoPS/CPR Split Blueprint)."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

EXP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXP_DIR / "scripts"))

import build_pruning_and_split_blueprint as mod


class TestPruningAndSplitBlueprint(unittest.TestCase):
    def test_highlights_strictly_within_85_chars(self) -> None:
        self.assertGreaterEqual(len(mod.CPR_HIGHLIGHTS), 3)
        self.assertLessEqual(len(mod.CPR_HIGHLIGHTS), 5)
        for h in mod.CPR_HIGHLIGHTS:
            self.assertLessEqual(len(h), 85, f"Highlight exceeds 85 chars ({len(h)}): {h}")

    def test_split_abstract_word_limits(self) -> None:
        self.assertLessEqual(len(mod.POPS_ABSTRACT_B1.split()), 200)
        self.assertLessEqual(len(mod.CPR_ABSTRACT_B2.split()), 250)

    def test_committed_blueprint_metrics_and_zero_orphans(self) -> None:
        out_json = EXP_DIR / "results" / "pruning_split_metrics.json"
        out_md = EXP_DIR / "BLUEPRINT_50PAGE_CPR_AND_POPS_SPLIT_12-29-2026.md"
        self.assertTrue(out_json.exists())
        self.assertTrue(out_md.exists())
        m = json.loads(out_json.read_text())
        opt_a = m["option_a_single_paper_cpr_50page_trim"]
        self.assertEqual(opt_a["orphaned_multi_cite_brackets"], 0)
        self.assertTrue(opt_a["meets_cpr_50_page_limit"])
        self.assertLessEqual(opt_a["projected_total_pages"], 50)
        opt_b = m["option_b_two_paper_split_open_question_6"]
        self.assertTrue(opt_b["paper_b1_pops_ef_adhd_case_study"]["meets_pops_200_word_abstract_limit"])
        self.assertTrue(opt_b["paper_b2_cpr_umbrella_failure_modes"]["meets_cpr_50_page_limit"])
        self.assertTrue(opt_b["paper_b2_cpr_umbrella_failure_modes"]["meets_cpr_250_word_abstract_limit"])


if __name__ == "__main__":
    unittest.main()
