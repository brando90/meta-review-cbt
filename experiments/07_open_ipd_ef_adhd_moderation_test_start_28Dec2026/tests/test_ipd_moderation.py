#!/usr/bin/env python3
"""Deterministic unit tests for Experiment 07 (Open-Data IPD Moderation Analyses)."""

from __future__ import annotations

import csv
import json
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

EXP_DIR = Path(__file__).resolve().parents[1]
REPO = EXP_DIR.parents[1]
sys.path.insert(0, str(EXP_DIR / "scripts"))

import run_ipd_moderation as mod


class TestIPDModeration(unittest.TestCase):
    def test_twostep_pure_model_based_synthetic(self) -> None:
        rows = []
        for _ in range(25):
            rows.append({"rew": 1.0, "trans": 1.0, "stay": 1.0})
            rows.append({"rew": 1.0, "trans": -1.0, "stay": 0.0})
            rows.append({"rew": -1.0, "trans": 1.0, "stay": 0.0})
            rows.append({"rew": -1.0, "trans": -1.0, "stay": 1.0})
        out = mod.compute_twostep_indices(pd.DataFrame(rows))
        self.assertEqual(out["n_valid"], 100)
        self.assertAlmostEqual(out["mbi_prob"], 2.0, places=6)
        self.assertAlmostEqual(out["mfi_prob"], 0.0, places=6)
        self.assertGreater(out["mbi_logit"], 1.5)

    def test_twostep_pure_model_free_synthetic(self) -> None:
        rows = []
        for _ in range(25):
            rows.append({"rew": 1.0, "trans": 1.0, "stay": 1.0})
            rows.append({"rew": 1.0, "trans": -1.0, "stay": 1.0})
            rows.append({"rew": -1.0, "trans": 1.0, "stay": 0.0})
            rows.append({"rew": -1.0, "trans": -1.0, "stay": 0.0})
        out = mod.compute_twostep_indices(pd.DataFrame(rows))
        self.assertAlmostEqual(out["mbi_prob"], 0.0, places=6)
        self.assertAlmostEqual(out["mfi_prob"], 1.0, places=6)
        self.assertAlmostEqual(out["mbi_logit"], 0.0, places=4)

    def test_ols_hc3_recovers_known_interaction_and_residualized_partial_r(self) -> None:
        rng = np.random.default_rng(42)
        n = 400
        arm = rng.integers(0, 2, size=n).astype(float)
        x = rng.normal(0.0, 1.0, size=n)
        y = 1.0 + 0.5 * arm - 0.3 * x + 0.8 * (arm * x) + rng.normal(0.0, 0.2, size=n)
        df = pd.DataFrame({"y": y, "arm": arm, "x": x, "ax": arm * x})
        res = mod.ols_hc3(df, "y", ["arm", "x", "ax"], "ax", n_boot=300, seed=7)
        self.assertEqual(res["n"], n)
        self.assertAlmostEqual(res["estimate"], 0.8, delta=0.08)
        self.assertLess(res["p_value"], 1e-10)
        self.assertGreater(res["partial_r"], 0.85)
        self.assertGreater(res["mdes_80_outcome_sd"], 0.0)

    def test_holm_bonferroni_exact(self) -> None:
        adj = mod.holm_bonferroni([0.01, 0.04, 0.03, 0.20])
        self.assertAlmostEqual(adj[0], 0.04, places=6)
        self.assertAlmostEqual(adj[2], 0.09, places=6)
        self.assertAlmostEqual(adj[1], 0.09, places=6)
        self.assertAlmostEqual(adj[3], 0.20, places=6)

    def test_committed_outputs_denominators_and_zero_cgt_sensitivity(self) -> None:
        summary_path = EXP_DIR / "results" / "ipd_moderation_summary.json"
        csv_path = EXP_DIR / "results" / "ipd_moderation_table.csv"
        fig_path = REPO / "latex" / "figures" / "fig3_ipd_moderation.pdf"
        self.assertTrue(summary_path.exists())
        self.assertTrue(csv_path.exists())
        self.assertTrue(fig_path.exists())
        self.assertGreater(fig_path.stat().st_size, 10_000)

        data = json.loads(summary_path.read_text())
        self.assertEqual(data["n_total_source_records"], 1401)
        self.assertEqual(data["n_distinct_primary_regression_records"], 1252)
        self.assertEqual(data["pips"]["n_participants_total"], 781)
        self.assertEqual(data["wettstein"]["n_participants_total"], 620)
        self.assertIn("T5z_wettstein_post_Total_x_LP_zero_cgt_ctrl", data["wettstein"]["models"])
        self.assertEqual(data["wettstein"]["models"]["T5z_wettstein_post_Total_x_LP_zero_cgt_ctrl"]["n"], 542)

        prim = data["primary_family_holm4"]
        self.assertEqual(len(prim), 4)
        for k, v in prim.items():
            self.assertGreaterEqual(v["p_holm_primary4"], v["p_value"] - 1e-12, k)
            self.assertLessEqual(v["p_holm_primary4"], 1.0, k)

        with csv_path.open() as f:
            rows = list(csv.DictReader(f))
        self.assertGreaterEqual(len(rows), 24)


if __name__ == "__main__":
    unittest.main()
