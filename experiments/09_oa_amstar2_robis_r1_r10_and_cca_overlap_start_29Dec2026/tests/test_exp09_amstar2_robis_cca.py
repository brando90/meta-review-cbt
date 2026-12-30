#!/usr/bin/env python3
"""Deterministic unit tests for Experiment 09 (Expanded R1-R10 OA AMSTAR-2/ROBIS Phase 3 & CCA Audit)."""

from __future__ import annotations

import csv
import json
import sys
import unittest
from pathlib import Path

EXP_DIR = Path(__file__).resolve().parents[1]
REPO = EXP_DIR.parents[1]
sys.path.insert(0, str(EXP_DIR / "scripts"))

import audit_expanded_amstar2_robis_cca as mod


class TestExp09AMSTAR2ROBISCCA(unittest.TestCase):
    def test_bib_doi_integrity_and_no_paywall_fabrication(self) -> None:
        bib_dois = mod.load_bib_dois()
        with (EXP_DIR / "data" / "expanded_r1_r10_amstar2_robis.csv").open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 48)
        seen_keys = set()
        for r in rows:
            k = r["bib_key"]
            self.assertNotIn(k, seen_keys, f"Duplicate bib_key {k}")
            seen_keys.add(k)
            self.assertIn(k, bib_dois)
            self.assertEqual(bib_dois[k], r["doi"].strip().lower())
            if r["access_level"] != "FULL_TEXT_VERIFIED":
                for col in mod.CRITICAL_DOMAINS + mod.ROBIS_DOMAINS + ["robis_phase3"]:
                    self.assertEqual(r[col], "UA", f"{k} {col} must remain UA without full text")

    def test_cca_formula_exact_pieper_2014(self) -> None:
        # 3 reviews: S1={a,b,c}, S2={b,c,d}, S3={c,d}; N=8, r=4, c=3 -> CCA = (8-4)/(4*3-4) = 4/8 = 0.50
        res = mod.compute_cca({"R1": {"a", "b", "c"}, "R2": {"b", "c", "d"}, "R3": {"c", "d"}})
        self.assertEqual(res["N_occurrences"], 8)
        self.assertEqual(res["r_unique_primary_studies"], 4)
        self.assertAlmostEqual(res["cca"], 0.50, places=8)
        self.assertEqual(res["pieper_band"], "Very High (>15%)")
        self.assertEqual(mod.normalize_study_tag("van Ballegooijen, 2013"), "vanballegooijen_2013")
        self.assertEqual(mod.normalize_study_tag("Van Beek, 2013"), "vanbeek_2013")
        self.assertEqual(
            mod.normalize_study_tag("Crits", fallback_year="2011", fallback_ref="Crits-Christoph P, Newman MG"),
            "critschristoph_2011",
        )

    def test_all_ten_reasons_covered_and_outputs_consistent(self) -> None:
        summ_p = EXP_DIR / "results" / "expanded_amstar2_robis_cca_summary.json"
        cca_p = EXP_DIR / "data" / "cca_primary_study_overlap_matrix.csv"
        tex_p = REPO / "latex" / "tables" / "tab_amstar2_robis.tex"
        self.assertTrue(summ_p.exists())
        self.assertTrue(cca_p.exists())
        self.assertTrue(tex_p.exists())

        s = json.loads(summ_p.read_text())
        self.assertEqual(s["total_tracked_reviews"], 48)
        self.assertEqual(s["full_text_total"], 35)
        self.assertEqual(s["reasons_covered_full_text_count"], 10)
        for rcode in [f"R{i}" for i in range(1, 11)]:
            self.assertGreaterEqual(s["reason_coverage_full_text_35"][rcode], 1, rcode)
        self.assertGreater(s["cca_primary_study_overlap"]["depression_cbt_3source_cluster"]["cca_pct"], 15.0)


if __name__ == "__main__":
    unittest.main()
