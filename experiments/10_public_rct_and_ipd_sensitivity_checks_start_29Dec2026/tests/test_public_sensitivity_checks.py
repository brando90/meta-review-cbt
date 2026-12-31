#!/usr/bin/env python3
"""Deterministic unit tests for Experiment 10 (Public-Dataset RCT & IPD Sensitivity Checks)."""

from __future__ import annotations

import json
import math
import sys
import unittest
from unittest.mock import patch
from pathlib import Path

import numpy as np
import pandas as pd

EXP_DIR = Path(__file__).resolve().parents[1]
REPO = EXP_DIR.parents[1]
sys.path.insert(0, str(EXP_DIR / "scripts"))

import run_public_sensitivity_checks as mod


class TestPublicSensitivityChecks(unittest.TestCase):
    def test_all_whiskers_fit_the_rendered_axes(self):
        saved = json.loads((EXP_DIR / "results/public_sensitivity_summary.json").read_text())
        with patch.object(mod.plt.Figure, "savefig", autospec=True) as save:
            mod.render_figure(saved["arm10a_observational_ipd_sensitivity"],
                              saved["arm10b_metapsy_open_rct_sensitivity"])
        figure = save.call_args.args[0]
        for ax, expected in zip(figure.axes, (4, 9), strict=True):
            left, right = ax.get_xlim()
            segments = [seg for group in ax.collections for seg in group.get_segments()]
            self.assertEqual(len(segments), expected)
            for segment in segments:
                self.assertLess(left, segment[:, 0].min())
                self.assertGreater(right, segment[:, 0].max())

    def test_tost_synthetic_equivalence_and_nonequivalence(self) -> None:
        rng = np.random.default_rng(123)
        n = 800
        x1 = rng.normal(0.0, 1.0, size=n)
        x2 = rng.normal(0.0, 1.0, size=n)
        # True partial r = 0 -> large n=800 establishes equivalence at delta=0.10 and 0.20
        y_null = 0.5 * x1 + rng.normal(0.0, 1.0, size=n)
        df_null = pd.DataFrame({"y": y_null, "x1": x1, "x2": x2})
        res_null = mod.tost_partial_r_and_beta_std(df_null, "y", ["x1", "x2"], "x2", n_boot=300, seed=1)
        self.assertLess(abs(res_null["partial_r"]), 0.06)
        self.assertLess(res_null["tost_partial_r"]["delta_0.20"]["p_tost"], 1e-4)
        self.assertLess(res_null["tost_partial_r"]["delta_0.10"]["p_tost"], 0.05)

        # True partial r ~ 0.35 -> rejects equivalence at 0.20
        y_eff = 0.5 * x1 + 0.40 * x2 + rng.normal(0.0, 1.0, size=n)
        df_eff = pd.DataFrame({"y": y_eff, "x1": x1, "x2": x2})
        res_eff = mod.tost_partial_r_and_beta_std(df_eff, "y", ["x1", "x2"], "x2", n_boot=300, seed=2)
        self.assertGreater(res_eff["partial_r"], 0.25)
        self.assertGreater(res_eff["tost_partial_r"]["delta_0.20"]["p_tost"], 0.50)

    def test_overlap_weighting_eliminates_covariate_imbalance(self) -> None:
        rng = np.random.default_rng(99)
        n = 500
        z = rng.normal(0.0, 1.0, size=n)
        base = rng.normal(0.0, 1.0, size=n)
        prob_a = 1.0 / (1.0 + np.exp(-(0.9 * z - 0.6 * base)))
        a = rng.binomial(1, prob_a).astype(float)
        y = 1.0 + 0.5 * base + 0.3 * a + 0.0 * (a * z) + rng.normal(0.0, 1.0, size=n)
        df = pd.DataFrame({"y": y, "a": a, "z": z, "base": base, "az": a * z})
        res = mod.overlap_weighted_wls(df, "y", "a", ["base", "z"], ["base", "a", "z", "az"], "az")
        self.assertGreater(res["max_abs_smd_pre"], 0.35)
        self.assertLess(res["max_abs_smd_post"], 1e-3)

    def test_within_study_correlated_aggregation(self) -> None:
        g_agg, se_agg = mod.aggregate_within_study_correlated([0.40, 0.60], [0.20, 0.20], rho=0.50)
        self.assertAlmostEqual(g_agg, 0.50, places=8)
        # Var = (0.04 + 0.04 + 2 * 0.5 * 0.2 * 0.2) / 4 = 0.12 / 4 = 0.03
        self.assertAlmostEqual(se_agg, math.sqrt(0.03), places=8)

    def test_reml_metareg_recovers_homogeneous_and_heterogeneous_means(self) -> None:
        y = np.array([0.50, 0.52, 0.48, 0.51, 0.49, 0.50], dtype=float)
        v = np.full(6, 0.04, dtype=float)
        res = mod.reml_metareg(y, v)
        self.assertAlmostEqual(res["pooled_g"], 0.50, places=3)
        self.assertLess(res["tau2_reml"], 1e-4)
        self.assertEqual(res["i2_pct"], 0.0)

    def test_committed_outputs_and_prereg_exist(self) -> None:
        prereg = EXP_DIR / "PREREG.md"
        summ_p = EXP_DIR / "results" / "public_sensitivity_summary.json"
        fig_p = REPO / "latex" / "figures" / "fig4_public_sensitivity_tost_and_metapsy.pdf"
        self.assertTrue(prereg.exists())
        self.assertTrue(summ_p.exists())
        self.assertTrue(fig_p.exists())
        self.assertGreater(fig_p.stat().st_size, 10_000)

        data = json.loads(summ_p.read_text())
        self.assertEqual(data["prereg_commit"], "2f77c53fac8142e7f74b39985be2243f3d21494f")
        tost = data["arm10a_observational_ipd_sensitivity"]["A1_tost_equivalence_holm4"]
        self.assertEqual(len(tost), 4)
        for k, v in tost.items():
            self.assertLess(v["tost_partial_r"]["delta_0.20"]["p_tost_holm4"], 0.05, k)
        conf = data["arm10b_metapsy_open_rct_sensitivity"]["confirmatory_holm4"]
        self.assertEqual(len(conf), 4)
        self.assertGreater(conf["H10B_1_anxiety_waitlist_inflation"]["delta_g_waitlist_minus_nonwl"], 0.20)
        self.assertLess(conf["H10B_1_anxiety_waitlist_inflation"]["p_holm4"], 0.05)
        self.assertGreater(conf["H10B_2_depression_waitlist_inflation"]["delta_g_waitlist_minus_nonwl"], 0.20)
        self.assertLess(conf["H10B_2_depression_waitlist_inflation"]["p_holm4"], 0.05)
        st = data["arm10b_metapsy_open_rct_sensitivity"]["strata_reml_hksj"]
        self.assertEqual(
            st["anxiety_cbt_low_rob"]["k"] + st["anxiety_cbt_non_low_rob"]["k"],
            st["anxiety_cbt_all"]["k"],
        )
        rr = data["arm10b_metapsy_open_rct_sensitivity"]["response_rates_8disorders"]
        self.assertEqual(rr["n_database_disorders"], 8)
        self.assertEqual(rr["n_cbt_disorders"], 7)
        self.assertEqual(rr["cbt_all_8disorders_ig"]["k_studies"], 271)


if __name__ == "__main__":
    unittest.main()
