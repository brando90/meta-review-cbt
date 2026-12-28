#!/usr/bin/env python3
"""Deterministic unit tests for Experiment 08 (PRISMA-P/PRIOR Draft Protocol & AMSTAR-2/ROBIS Audit)."""

from __future__ import annotations

import csv
import json
import sys
import unittest
from pathlib import Path

EXP_DIR = Path(__file__).resolve().parents[1]
REPO = EXP_DIR.parents[1]
sys.path.insert(0, str(EXP_DIR / "scripts"))

import audit_amstar2_robis as mod


class TestAMSTAR2ROBIS(unittest.TestCase):
    def test_bib_doi_integrity_and_no_paywall_fabrication(self) -> None:
        bib_dois = mod.load_bib_dois()
        with (EXP_DIR / "data" / "core_meta_analyses_amstar2_robis.csv").open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 24)
        for r in rows:
            self.assertIn(r["bib_key"], bib_dois)
            self.assertEqual(bib_dois[r["bib_key"]], r["doi"].strip().lower())
            if r["access_level"] != "FULL_TEXT_VERIFIED":
                for col in mod.CRITICAL_DOMAINS + mod.ROBIS_DOMAINS:
                    self.assertEqual(r[col], "UA", f"{r['bib_key']} {col} must be UA without full text")
                self.assertEqual(mod.score_amstar2(r)["rating"], "Pending Full Text")
                self.assertEqual(mod.score_robis_prelim_domains(r), "Pending Full Text")

    def test_amstar2_partial_yes_and_flaw_rules(self) -> None:
        base = {
            "access_level": "FULL_TEXT_VERIFIED",
            "review_type": "Primary_MA",
            "i2_protocol": "Yes",
            "i4_search": "Partial_Yes",
            "i7_excluded_list": "Yes",
            "i9_rob_tool": "Partial_Yes",
            "i11_stat_methods": "Yes",
            "i13_rob_interp": "Yes",
            "i15_pub_bias": "Yes",
        }
        self.assertEqual(mod.score_amstar2(base, strict_supp=True)["critical_flaws"], 0)
        one_flaw = dict(base, i7_excluded_list="No_Counts_Only")
        self.assertEqual(mod.score_amstar2(one_flaw, strict_supp=True)["rating"], "Low (1 critical flaw)")
        two_flaws = dict(base, i2_protocol="No", i7_excluded_list="No_Counts_Only")
        self.assertTrue(mod.score_amstar2(two_flaws, strict_supp=True)["rating"].startswith("Critically Low"))
        supp_row = dict(base, i7_excluded_list="Yes_In_Supp")
        self.assertEqual(mod.score_amstar2(supp_row, strict_supp=False)["critical_flaws"], 0)
        self.assertEqual(mod.score_amstar2(supp_row, strict_supp=True)["critical_flaws"], 1)

    def test_committed_outputs_exist_and_agree(self) -> None:
        proto = EXP_DIR / "protocol_prisma_prior_draft.md"
        summ_p = EXP_DIR / "results" / "amstar2_robis_summary.json"
        tex_p = REPO / "latex" / "tables" / "tab_amstar2_robis.tex"
        self.assertTrue(proto.exists())
        self.assertTrue(summ_p.exists())
        self.assertTrue(tex_p.exists())
        self.assertIn("NOT YET REGISTERED", proto.read_text())
        summ = json.loads(summ_p.read_text())
        self.assertEqual(summ["total_core_reviews"], 24)
        self.assertEqual(summ["full_text_total"], 10)
        self.assertEqual(summ["access_counts"]["ABSTRACT_ONLY_PAYWALLED"], 13)
        self.assertEqual(summ["access_counts"]["RETRIEVAL_STUB_PMC"], 1)
        self.assertEqual(summ["full_text_protocol_registered_count"], 6)
        self.assertNotIn("R7", summ["reason_coverage_all_24"])
        self.assertNotIn("R8", summ["reason_coverage_all_24"])


if __name__ == "__main__":
    unittest.main()
