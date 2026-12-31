#!/usr/bin/env python3
"""Experiment 10: Pre-Registered Public-Dataset Sensitivity & Equivalence Checks.

Locked Pre-Registration: PREREG.md committed at git SHA 2f77c53 on origin/main
before writing or running this script (Scientific Rigor 12; $0.00 spend, 0 LLM calls).

Executes two complementary empirical arms:
  Arm 10A — Observational Adult IPD Equivalence (TOST), Propensity-Score Overlap
            Weighting, Bottom-Quartile Impairment Tail, and Task/Dose Sensitivity
            across Donegan et al. (2025, PIPS N=781) and Wettstein et al. (2026,
            Adult ADHD N=620).
  Arm 10B — Open Randomized Controlled Trial (RCT) Trial-Level Meta-Analytic
            Sensitivity Suite across 6 SHA-256-verified ODC-By-1.0 Metapsy
            databases (GAD, Panic, SAD, Depression, Transdiagnostic, 8-Disorder
            Response Rates), enforcing strict study-level independence (rho=0.50
            within-study correlation), REML + truncated Hartung-Knapp-Sidik-Jonkman
            (HKSJ) 95% CIs, 95% prediction intervals, and Holm-Bonferroni correction.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import sys
import urllib.request
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import optimize, stats

REPO = Path(__file__).resolve().parents[3]
EXP_DIR = Path(__file__).resolve().parents[1]
EXP07_SCRIPTS = REPO / "experiments" / "07_open_ipd_ef_adhd_moderation_test_start_28Dec2026" / "scripts"
sys.path.insert(0, str(EXP07_SCRIPTS))

import run_ipd_moderation as exp07

CACHE_DIR = REPO / "_build" / "exp10_cache"
RESULTS_DIR = EXP_DIR / "results"
FIG_OUT = REPO / "latex" / "figures" / "fig4_public_sensitivity_tost_and_metapsy.pdf"

METAPSY_SOURCES = {
    "gad": {
        "repo": "data-gad-psyctr",
        "branch": "master",
        "doi": "10.5281/zenodo.10185216",
        "license": "ODC-By-1.0",
        "url": "https://raw.githubusercontent.com/metapsy-project/data-gad-psyctr/master/data.csv",
        "sha256": "e7057502c8248539978e09ffbbec8c954d2f104877cb713e35edb5cf68256981",
        "sign_flip": -1.0,  # In data-gad-psyctr, negative .g = lower anxiety symptoms in treatment arm 1
    },
    "panic": {
        "repo": "data-panic-psyctr",
        "branch": "master",
        "doi": "10.5281/zenodo.7863722",
        "license": "ODC-By-1.0",
        "url": "https://raw.githubusercontent.com/metapsy-project/data-panic-psyctr/master/data.csv",
        "sha256": "1332178036e71995aff3f1145efa13160c8e75845327a6f681d6ad32d97d5e24",
        "sign_flip": -1.0,  # In data-panic-psyctr, negative .g = lower panic symptoms in treatment arm 1
    },
    "sad": {
        "repo": "data-sad-psyctr",
        "branch": "master",
        "doi": "10.5281/zenodo.12726122",
        "license": "ODC-By-1.0",
        "url": "https://raw.githubusercontent.com/metapsy-project/data-sad-psyctr/master/data.csv",
        "sha256": "56c6f3902e45e275e8c392423429907cc5096f8eaef2291b877bff5ef67c3694",
        "sign_flip": +1.0,  # Positive .g = favorable to treatment arm 1
    },
    "depression": {
        "repo": "data-depression-psyctr",
        "branch": "main",
        "doi": "10.5281/zenodo.7254845",
        "license": "ODC-By-1.0",
        "url": "https://raw.githubusercontent.com/metapsy-project/data-depression-psyctr/main/data.csv",
        "sha256": "4695dcf3fb9e8852411ac53aedf592d697743b9bc081569abbe59eefd587d98d",
        "sign_flip": +1.0,  # Positive .g = favorable to treatment arm 1
    },
    "transdiag": {
        "repo": "data-depression-anxiety-transdiagnostic",
        "branch": "main",
        "doi": "10.5281/zenodo.7243836",
        "license": "ODC-By-1.0",
        "url": "https://raw.githubusercontent.com/metapsy-project/data-depression-anxiety-transdiagnostic/main/data.csv",
        "sha256": "77a44430719cce5a2e11094e174c8b5a1dd5c1ed3b631dd0b5a49ec59f26a5f6",
        "sign_flip": +1.0,  # Positive .g = favorable to treatment arm 1
    },
    "response": {
        "repo": "data-total-response",
        "branch": "master",
        "doi": "10.5281/zenodo.8408317",
        "license": "ODC-By-1.0",
        "url": "https://raw.githubusercontent.com/metapsy-project/data-total-response/master/data.csv",
        "sha256": "1f46c55c95ca72f2ee594198393219c95f2b7f79cdd56c940b0fc44e48710bd6",
        "sign_flip": +1.0,
    },
}


def ensure_metapsy_files() -> dict[str, Path]:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    out: dict[str, Path] = {}
    for key, meta in METAPSY_SOURCES.items():
        path = CACHE_DIR / f"metapsy_{key}.csv"
        if not path.exists():
            req = urllib.request.Request(meta["url"], headers={"User-Agent": "meta-review-cbt/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                path.write_bytes(resp.read())
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != meta["sha256"]:
            raise RuntimeError(f"SHA-256 mismatch for metapsy_{key}.csv: expected {meta['sha256']}, got {digest}")
        out[key] = path
    return out


# ==============================================================================
# ARM 10A: OBSERVATIONAL IPD EQUIVALENCE (TOST), OVERLAP WEIGHTS & TAIL CHECKS
# ==============================================================================

def tost_partial_r_and_beta_std(
    df: pd.DataFrame,
    y_col: str,
    x_cols: list[str],
    target_term: str,
    margins: tuple[float, ...] = (0.10, 0.20),
    n_boot: int = 5000,
    seed: int = 20261229,
) -> dict[str, Any]:
    """Compute exact Fisher-z & bootstrap TOST for FWL partial r and HC3 standardized beta."""
    base_res = exp07.ols_hc3(df, y_col, x_cols, target_term, n_boot=1000, seed=20261228)
    sub = df[[y_col] + x_cols].dropna().copy()
    n = len(sub)
    y = sub[y_col].to_numpy(dtype=float)
    X = np.column_stack([np.ones(n)] + [sub[c].to_numpy(dtype=float) for c in x_cols])
    names = ["intercept"] + x_cols
    k = X.shape[1]
    idx = names.index(target_term)
    p_cov = k - 2  # non-intercept covariates partialled out
    df_resid = n - k

    other_cols = [j for j in range(k) if j != idx]
    Q_other, _ = np.linalg.qr(X[:, other_cols])
    y_res = y - Q_other @ (Q_other.T @ y)
    x_res = X[:, idx] - Q_other @ (Q_other.T @ X[:, idx])
    r_part = float(np.corrcoef(y_res, x_res)[0, 1])

    # Fisher-z SE for partial correlation controlling for p_cov variables: 1 / sqrt(n - p_cov - 3)
    se_z = 1.0 / math.sqrt(max(1, n - p_cov - 3))
    z_val = math.atanh(max(-0.999999, min(0.999999, r_part)))
    z90_low = math.tanh(z_val - stats.norm.ppf(0.95) * se_z)
    z90_high = math.tanh(z_val + stats.norm.ppf(0.95) * se_z)
    min_equiv_r_90 = math.tanh(abs(z_val) + stats.norm.ppf(0.95) * se_z)

    # Bootstrap 90% CI for partial r
    rng = np.random.default_rng(seed)
    boot_r = np.empty(n_boot, dtype=float)
    for b in range(n_boot):
        draw = rng.integers(0, n, size=n)
        Xb = X[draw]
        yb = y[draw]
        try:
            Qb, _ = np.linalg.qr(Xb[:, other_cols])
            yr = yb - Qb @ (Qb.T @ yb)
            xr = Xb[:, idx] - Qb @ (Qb.T @ Xb[:, idx])
            boot_r[b] = float(np.corrcoef(yr, xr)[0, 1])
        except Exception:
            boot_r[b] = np.nan
    boot_r_valid = boot_r[~np.isnan(boot_r)]
    boot90_r = [float(np.percentile(boot_r_valid, 5.0)), float(np.percentile(boot_r_valid, 95.0))]

    # Standardized HC3 regression coefficient beta_std = B / SD(Y)
    y_sd = float(np.std(y, ddof=1))
    beta_std = base_res["estimate"] / y_sd
    se_std = base_res["se_hc3"] / y_sd
    t_crit_90 = float(stats.t.ppf(0.95, df=df_resid))
    ci90_beta_std = [float(beta_std - t_crit_90 * se_std), float(beta_std + t_crit_90 * se_std)]
    min_equiv_beta_std_90 = float(abs(beta_std) + t_crit_90 * se_std)

    tost_r: dict[str, Any] = {}
    tost_beta_std: dict[str, Any] = {}
    for delta in margins:
        key = f"delta_{delta:.2f}"
        z_delta = math.atanh(delta)
        # H01: r <= -delta vs H11: r > -delta; H02: r >= +delta vs H12: r < +delta
        p_low_r = float(stats.norm.sf((z_val + z_delta) / se_z))
        p_high_r = float(stats.norm.sf((z_delta - z_val) / se_z))
        p_tost_r = max(p_low_r, p_high_r)
        tost_r[key] = {
            "margin": delta,
            "p_lower": p_low_r,
            "p_upper": p_high_r,
            "p_tost": p_tost_r,
        }

        p_low_b = float(stats.t.sf((beta_std + delta) / se_std, df=df_resid))
        p_high_b = float(stats.t.sf((delta - beta_std) / se_std, df=df_resid))
        p_tost_b = max(p_low_b, p_high_b)
        tost_beta_std[key] = {
            "margin": delta,
            "p_lower": p_low_b,
            "p_upper": p_high_b,
            "p_tost": p_tost_b,
        }

    return {
        "n": n,
        "df_resid": df_resid,
        "partial_r": r_part,
        "ci90_partial_r_fisher": [float(z90_low), float(z90_high)],
        "ci90_partial_r_boot": boot90_r,
        "min_detectable_equiv_r_90": float(min_equiv_r_90),
        "beta_std": float(beta_std),
        "se_beta_std_hc3": float(se_std),
        "ci90_beta_std_hc3": ci90_beta_std,
        "min_detectable_equiv_beta_std_90": min_equiv_beta_std_90,
        "tost_partial_r": tost_r,
        "tost_beta_std": tost_beta_std,
    }


def overlap_weighted_wls(
    df: pd.DataFrame,
    y_col: str,
    treat_col: str,
    ps_covs: list[str],
    x_cols: list[str],
    target_term: str,
) -> dict[str, Any]:
    """Li, Morgan, & Zaslavsky (2018) propensity-score overlap-weighted WLS with HC3 sandwich SE."""
    needed = list(dict.fromkeys([y_col, treat_col] + ps_covs + x_cols))
    sub = df[needed].dropna().copy()
    n = len(sub)
    a = sub[treat_col].to_numpy(dtype=float)

    # Standardize propensity covariates for numerical stability
    Z_ps = np.column_stack([np.ones(n)] + [
        ((sub[c] - sub[c].mean()) / max(float(sub[c].std(ddof=1)), 1e-8)).to_numpy(dtype=float)
        for c in ps_covs
    ])
    lam = 1e-4

    def ps_loss_grad(theta: np.ndarray) -> tuple[float, np.ndarray]:
        eta = np.clip(Z_ps @ theta, -30.0, 30.0)
        p = 1.0 / (1.0 + np.exp(-eta))
        loss = float(np.sum(np.logaddexp(0.0, eta) - a * eta) + 0.5 * lam * np.sum(theta[1:] ** 2))
        grad = Z_ps.T @ (p - a)
        grad[1:] += lam * theta[1:]
        return loss, grad

    opt = optimize.minimize(ps_loss_grad, np.zeros(Z_ps.shape[1]), jac=True, method="BFGS")
    e_hat = 1.0 / (1.0 + np.exp(-np.clip(Z_ps @ opt.x, -30.0, 30.0)))

    # Overlap weights: w_1 = 1 - e, w_0 = e, normalized to sum to n/2 per arm
    w = np.where(a == 1.0, 1.0 - e_hat, e_hat)
    w1_sum = float(np.sum(w[a == 1.0]))
    w0_sum = float(np.sum(w[a == 0.0]))
    w = np.where(a == 1.0, w * (0.5 * n / w1_sum), w * (0.5 * n / w0_sum))

    # Pre vs post covariate balance (SMD)
    smd_pre: dict[str, float] = {}
    smd_post: dict[str, float] = {}
    for c in ps_covs:
        vals = sub[c].to_numpy(dtype=float)
        v1, v0 = vals[a == 1.0], vals[a == 0.0]
        sp = math.sqrt(0.5 * (float(np.var(v1, ddof=1)) + float(np.var(v0, ddof=1))))
        sp = max(sp, 1e-8)
        smd_pre[c] = float((np.mean(v1) - np.mean(v0)) / sp)
        m1_w = float(np.average(v1, weights=w[a == 1.0]))
        m0_w = float(np.average(v0, weights=w[a == 0.0]))
        smd_post[c] = float((m1_w - m0_w) / sp)

    # Effective sample size (Kish ESS)
    ess_1 = float((np.sum(w[a == 1.0]) ** 2) / np.sum(w[a == 1.0] ** 2))
    ess_0 = float((np.sum(w[a == 0.0]) ** 2) / np.sum(w[a == 0.0] ** 2))

    # WLS + HC3 sandwich covariance
    y = sub[y_col].to_numpy(dtype=float)
    X = np.column_stack([np.ones(n)] + [sub[c].to_numpy(dtype=float) for c in x_cols])
    names = ["intercept"] + x_cols
    k = X.shape[1]
    df_resid = n - k

    sw = np.sqrt(w)
    Xw = X * sw[:, None]
    yw = y * sw
    XtWX_inv = np.linalg.inv(Xw.T @ Xw)
    beta = XtWX_inv @ (Xw.T @ yw)
    resid = y - X @ beta
    hat = np.einsum("ij,jk,ik->i", Xw, XtWX_inv, Xw)
    meat_scale = (w * resid / np.maximum(1.0 - hat, 1e-6)) ** 2
    cov_hc3 = XtWX_inv @ (X.T * meat_scale) @ X @ XtWX_inv
    se_hc3 = np.sqrt(np.diag(cov_hc3))

    idx = names.index(target_term)
    est = float(beta[idx])
    se = float(se_hc3[idx])
    t_stat = est / se
    p_val = float(2.0 * stats.t.sf(abs(t_stat), df=df_resid))
    t_crit = float(stats.t.ppf(0.975, df=df_resid))
    y_sd = float(np.std(y, ddof=1))

    return {
        "n": n,
        "ess_treated": ess_1,
        "ess_control": ess_0,
        "max_abs_smd_pre": float(max(abs(v) for v in smd_pre.values())),
        "max_abs_smd_post": float(max(abs(v) for v in smd_post.values())),
        "smd_pre": smd_pre,
        "smd_post": smd_post,
        "estimate": est,
        "se_hc3": se,
        "beta_std": float(est / y_sd),
        "ci95_hc3": [float(est - t_crit * se), float(est + t_crit * se)],
        "p_value": p_val,
    }


def run_arm10a() -> dict[str, Any]:
    paths = exp07.ensure_cached_files()
    pips_res, pips_wide = exp07.analyze_pips(paths)
    wett_res, wett_df = exp07.analyze_wettstein(paths)

    # Prepare analytic dataframes matching Exp 07 T1, T2, T5, T6
    sub_ta = pips_wide[pips_wide["treatment_group"].isin(["iCBT", "Antidepressant"])].copy()
    sub_ta["is_iCBT"] = (sub_ta["treatment_group"] == "iCBT").astype(float)
    sub_ta["z_mbi_prob_sub"] = exp07.zscore(sub_ta["mbi_prob"])
    sub_ta["icbt_x_mbi_prob"] = sub_ta["is_iCBT"] * sub_ta["z_mbi_prob_sub"]

    sub_icbt = pips_wide[pips_wide["treatment_group"] == "iCBT"].copy()
    sub_icbt["z_mbi_prob_icbt"] = exp07.zscore(sub_icbt["mbi_prob"])

    sub_post = wett_df.dropna(subset=["Totaalvoor", "TotaalNa", "LP", "Lft", "Sekse"]).copy()
    sub_post["z_LP"] = exp07.zscore(sub_post["LP"])
    sub_post["cbt_x_zLP"] = sub_post["is_CBT"] * sub_post["z_LP"]

    sub_ph = wett_df.dropna(subset=["PH", "PHna", "LP", "Lft", "Sekse"]).copy()
    sub_ph["z_LP"] = exp07.zscore(sub_ph["LP"])
    sub_ph["cbt_x_zLP"] = sub_ph["is_CBT"] * sub_ph["z_LP"]

    # A1: Formal TOST Equivalence Bounds (m=4)
    tost_specs = [
        ("T1_pips_icbt_vs_antidep_AD", sub_ta, "AD_fu",
         ["AD_base", "is_iCBT", "z_mbi_prob_sub", "icbt_x_mbi_prob", "age", "sex", "education"], "icbt_x_mbi_prob"),
        ("T2_pips_within_icbt_AD", sub_icbt, "AD_fu",
         ["AD_base", "z_mbi_prob_icbt", "age", "sex", "education"], "z_mbi_prob_icbt"),
        ("T5_wettstein_Total_x_LP", sub_post, "TotaalNa",
         ["Totaalvoor", "is_CBT", "z_LP", "cbt_x_zLP", "Lft", "Sekse"], "cbt_x_zLP"),
        ("T6_wettstein_PH_x_LP", sub_ph, "PHna",
         ["PH", "is_CBT", "z_LP", "cbt_x_zLP", "Lft", "Sekse"], "cbt_x_zLP"),
    ]
    tost_results: dict[str, Any] = {}
    for name, d, y_c, x_cs, targ in tost_specs:
        tost_results[name] = tost_partial_r_and_beta_std(d, y_c, x_cs, targ)

    for metric_key in ("tost_partial_r", "tost_beta_std"):
        for d_key in ("delta_0.10", "delta_0.20"):
            raw_ps = [tost_results[nm][metric_key][d_key]["p_tost"] for nm, *_ in tost_specs]
            holm_ps = exp07.holm_bonferroni(raw_ps)
            for (nm, *_), ph in zip(tost_specs, holm_ps):
                tost_results[nm][metric_key][d_key]["p_tost_holm4"] = ph
                tost_results[nm][metric_key][d_key]["equivalent_holm05"] = bool(ph < 0.05)

    # A2: Propensity-Score Overlap Weighting (m=3 between-arm interactions)
    ow_specs = [
        ("T1_ow_pips_icbt_vs_antidep_AD", sub_ta, "AD_fu", "is_iCBT",
         ["AD_base", "z_mbi_prob_sub", "age", "sex", "education"],
         ["AD_base", "is_iCBT", "z_mbi_prob_sub", "icbt_x_mbi_prob", "age", "sex", "education"], "icbt_x_mbi_prob"),
        ("T5_ow_wettstein_Total_x_LP", sub_post, "TotaalNa", "is_CBT",
         ["Totaalvoor", "z_LP", "Lft", "Sekse"],
         ["Totaalvoor", "is_CBT", "z_LP", "cbt_x_zLP", "Lft", "Sekse"], "cbt_x_zLP"),
        ("T6_ow_wettstein_PH_x_LP", sub_ph, "PHna", "is_CBT",
         ["PH", "z_LP", "Lft", "Sekse"],
         ["PH", "is_CBT", "z_LP", "cbt_x_zLP", "Lft", "Sekse"], "cbt_x_zLP"),
    ]
    ow_results: dict[str, Any] = {}
    for name, d, y_c, tr_c, ps_cs, x_cs, targ in ow_specs:
        ow_results[name] = overlap_weighted_wls(d, y_c, tr_c, ps_cs, x_cs, targ)
    ow_holm = exp07.holm_bonferroni([ow_results[nm]["p_value"] for nm, *_ in ow_specs])
    for (nm, *_), ph in zip(ow_specs, ow_holm):
        ow_results[nm]["p_holm3"] = ph

    # A3: Clinical Impairment Tail (Bottom-Quartile <= P25) & Quadratic Curvature (m=4)
    tail_results: dict[str, Any] = {}
    q25_ta = float(sub_ta["mbi_prob"].quantile(0.25))
    sub_ta_q = sub_ta.dropna(subset=["mbi_prob"]).copy()
    sub_ta_q["low_ef"] = (sub_ta_q["mbi_prob"] <= q25_ta).astype(float)
    sub_ta_q["icbt_x_low_ef"] = sub_ta_q["is_iCBT"] * sub_ta_q["low_ef"]
    sub_ta_q["z_mbi_sq"] = sub_ta_q["z_mbi_prob_sub"] ** 2
    sub_ta_q["icbt_x_zmbi_sq"] = sub_ta_q["is_iCBT"] * sub_ta_q["z_mbi_sq"]
    tail_results["T1_tail_pips_icbt_vs_antidep_AD"] = exp07.ols_hc3(
        sub_ta_q, "AD_fu", ["AD_base", "is_iCBT", "low_ef", "icbt_x_low_ef", "age", "sex", "education"],
        "icbt_x_low_ef", n_boot=2000, seed=20261229,
    )
    tail_results["T1_tail_pips_icbt_vs_antidep_AD"]["q25_cutoff"] = q25_ta
    tail_results["T1_tail_pips_icbt_vs_antidep_AD"]["quad_interaction_p"] = exp07.ols_hc3(
        sub_ta_q, "AD_fu",
        ["AD_base", "is_iCBT", "z_mbi_prob_sub", "icbt_x_mbi_prob", "z_mbi_sq", "icbt_x_zmbi_sq", "age", "sex", "education"],
        "icbt_x_zmbi_sq", n_boot=500, seed=20261229,
    )["p_value"]

    q25_icbt = float(sub_icbt["mbi_prob"].quantile(0.25))
    sub_icbt_q = sub_icbt.dropna(subset=["mbi_prob"]).copy()
    sub_icbt_q["low_ef"] = (sub_icbt_q["mbi_prob"] <= q25_icbt).astype(float)
    sub_icbt_q["z_mbi_sq"] = sub_icbt_q["z_mbi_prob_icbt"] ** 2
    tail_results["T2_tail_pips_within_icbt_AD"] = exp07.ols_hc3(
        sub_icbt_q, "AD_fu", ["AD_base", "low_ef", "age", "sex", "education"],
        "low_ef", n_boot=2000, seed=20261229,
    )
    tail_results["T2_tail_pips_within_icbt_AD"]["q25_cutoff"] = q25_icbt
    tail_results["T2_tail_pips_within_icbt_AD"]["quad_term_p"] = exp07.ols_hc3(
        sub_icbt_q, "AD_fu", ["AD_base", "z_mbi_prob_icbt", "z_mbi_sq", "age", "sex", "education"],
        "z_mbi_sq", n_boot=500, seed=20261229,
    )["p_value"]

    q25_w = float(sub_post["LP"].quantile(0.25))
    sub_post_q = sub_post.copy()
    sub_post_q["low_lp"] = (sub_post_q["LP"] <= q25_w).astype(float)
    sub_post_q["cbt_x_low_lp"] = sub_post_q["is_CBT"] * sub_post_q["low_lp"]
    sub_post_q["z_lp_sq"] = sub_post_q["z_LP"] ** 2
    sub_post_q["cbt_x_zlp_sq"] = sub_post_q["is_CBT"] * sub_post_q["z_lp_sq"]
    tail_results["T5_tail_wettstein_Total_x_lowLP"] = exp07.ols_hc3(
        sub_post_q, "TotaalNa", ["Totaalvoor", "is_CBT", "low_lp", "cbt_x_low_lp", "Lft", "Sekse"],
        "cbt_x_low_lp", n_boot=2000, seed=20261229,
    )
    tail_results["T5_tail_wettstein_Total_x_lowLP"]["q25_cutoff"] = q25_w
    tail_results["T5_tail_wettstein_Total_x_lowLP"]["quad_interaction_p"] = exp07.ols_hc3(
        sub_post_q, "TotaalNa",
        ["Totaalvoor", "is_CBT", "z_LP", "cbt_x_zLP", "z_lp_sq", "cbt_x_zlp_sq", "Lft", "Sekse"],
        "cbt_x_zlp_sq", n_boot=500, seed=20261229,
    )["p_value"]

    q25_ph = float(sub_ph["LP"].quantile(0.25))
    sub_ph_q = sub_ph.copy()
    sub_ph_q["low_lp"] = (sub_ph_q["LP"] <= q25_ph).astype(float)
    sub_ph_q["cbt_x_low_lp"] = sub_ph_q["is_CBT"] * sub_ph_q["low_lp"]
    sub_ph_q["z_lp_sq"] = sub_ph_q["z_LP"] ** 2
    sub_ph_q["cbt_x_zlp_sq"] = sub_ph_q["is_CBT"] * sub_ph_q["z_lp_sq"]
    tail_results["T6_tail_wettstein_PH_x_lowLP"] = exp07.ols_hc3(
        sub_ph_q, "PHna", ["PH", "is_CBT", "low_lp", "cbt_x_low_lp", "Lft", "Sekse"],
        "cbt_x_low_lp", n_boot=2000, seed=20261229,
    )
    tail_results["T6_tail_wettstein_PH_x_lowLP"]["q25_cutoff"] = q25_ph
    tail_results["T6_tail_wettstein_PH_x_lowLP"]["quad_interaction_p"] = exp07.ols_hc3(
        sub_ph_q, "PHna",
        ["PH", "is_CBT", "z_LP", "cbt_x_zLP", "z_lp_sq", "cbt_x_zlp_sq", "Lft", "Sekse"],
        "cbt_x_zlp_sq", n_boot=500, seed=20261229,
    )["p_value"]

    tail_keys = list(tail_results.keys())
    tail_holm = exp07.holm_bonferroni([tail_results[k]["p_value"] for k in tail_keys])
    for k, ph in zip(tail_keys, tail_holm):
        tail_results[k]["p_holm4"] = ph
        # drop bulky all_coefs to keep summary JSON concise
        tail_results[k].pop("all_coefs", None)

    # A4: Task-Engagement & Continuous Session-Dose Sensitivity
    # Donegan et al.'s 150-trial Two-Step Task has at most 149 post-trial-1 stay transitions (max n_valid = 149);
    # evaluate both (i) >= 135 valid transitions (>=90%) AND stay_rate in (0.05, 0.95) and (ii) stay_rate in (0.05, 0.95) alone.
    pips_qc = pips_wide[
        (pips_wide["n_valid"] >= 135) & (pips_wide["stay_rate"] > 0.05) & (pips_wide["stay_rate"] < 0.95)
    ].copy()
    sub_ta_qc = pips_qc[pips_qc["treatment_group"].isin(["iCBT", "Antidepressant"])].copy()
    sub_ta_qc["is_iCBT"] = (sub_ta_qc["treatment_group"] == "iCBT").astype(float)
    sub_ta_qc["z_mbi_qc"] = exp07.zscore(sub_ta_qc["mbi_prob"])
    sub_ta_qc["icbt_x_mbi_qc"] = sub_ta_qc["is_iCBT"] * sub_ta_qc["z_mbi_qc"]
    t1_qc = exp07.ols_hc3(
        sub_ta_qc, "AD_fu", ["AD_base", "is_iCBT", "z_mbi_qc", "icbt_x_mbi_qc", "age", "sex", "education"],
        "icbt_x_mbi_qc", n_boot=1000, seed=20261229,
    )
    t1_qc.pop("all_coefs", None)

    sub_icbt_qc = pips_qc[pips_qc["treatment_group"] == "iCBT"].copy()
    sub_icbt_qc["z_mbi_qc"] = exp07.zscore(sub_icbt_qc["mbi_prob"])
    t2_qc = exp07.ols_hc3(
        sub_icbt_qc, "AD_fu", ["AD_base", "z_mbi_qc", "age", "sex", "education"],
        "z_mbi_qc", n_boot=1000, seed=20261229,
    )
    t2_qc.pop("all_coefs", None)

    pips_stay = pips_wide[(pips_wide["stay_rate"] > 0.05) & (pips_wide["stay_rate"] < 0.95)].copy()
    sub_ta_stay = pips_stay[pips_stay["treatment_group"].isin(["iCBT", "Antidepressant"])].copy()
    sub_ta_stay["is_iCBT"] = (sub_ta_stay["treatment_group"] == "iCBT").astype(float)
    sub_ta_stay["z_mbi_stay"] = exp07.zscore(sub_ta_stay["mbi_prob"])
    sub_ta_stay["icbt_x_mbi_stay"] = sub_ta_stay["is_iCBT"] * sub_ta_stay["z_mbi_stay"]
    t1_stay = exp07.ols_hc3(
        sub_ta_stay, "AD_fu", ["AD_base", "is_iCBT", "z_mbi_stay", "icbt_x_mbi_stay", "age", "sex", "education"],
        "icbt_x_mbi_stay", n_boot=1000, seed=20261229,
    )
    t1_stay.pop("all_coefs", None)

    sub_icbt_stay = pips_stay[pips_stay["treatment_group"] == "iCBT"].copy()
    sub_icbt_stay["z_mbi_stay"] = exp07.zscore(sub_icbt_stay["mbi_prob"])
    t2_stay = exp07.ols_hc3(
        sub_icbt_stay, "AD_fu", ["AD_base", "z_mbi_stay", "age", "sex", "education"],
        "z_mbi_stay", n_boot=1000, seed=20261229,
    )
    t2_stay.pop("all_coefs", None)

    sub_dose = sub_post.dropna(subset=["CGT"]).copy()
    sub_dose["z_CGT"] = exp07.zscore(sub_dose["CGT"])
    sub_dose["zCGT_x_zLP"] = sub_dose["z_CGT"] * sub_dose["z_LP"]
    t5_dose = exp07.ols_hc3(
        sub_dose, "TotaalNa", ["Totaalvoor", "z_CGT", "z_LP", "zCGT_x_zLP", "Lft", "Sekse"],
        "zCGT_x_zLP", n_boot=1000, seed=20261229,
    )
    t5_dose.pop("all_coefs", None)

    sub_dose_ph = sub_ph.dropna(subset=["CGT"]).copy()
    sub_dose_ph["z_CGT"] = exp07.zscore(sub_dose_ph["CGT"])
    sub_dose_ph["zCGT_x_zLP"] = sub_dose_ph["z_CGT"] * sub_dose_ph["z_LP"]
    t6_dose = exp07.ols_hc3(
        sub_dose_ph, "PHna", ["PH", "z_CGT", "z_LP", "zCGT_x_zLP", "Lft", "Sekse"],
        "zCGT_x_zLP", n_boot=1000, seed=20261229,
    )
    t6_dose.pop("all_coefs", None)

    return {
        "A1_tost_equivalence_holm4": tost_results,
        "A2_overlap_weighted_holm3": ow_results,
        "A3_bottom_quartile_tail_holm4": tail_results,
        "A4_quality_and_dose_sensitivity": {
            "pips_n_total": int(len(pips_wide)),
            "pips_n_passing_twostep_qc": int(len(pips_qc)),
            "pips_n_passing_stay_rate_only": int(len(pips_stay)),
            "T1_twostep_qc": t1_qc,
            "T2_twostep_qc": t2_qc,
            "T1_stay_rate_only": t1_stay,
            "T2_stay_rate_only": t2_stay,
            "T5_wettstein_continuous_CGT_x_LP": t5_dose,
            "T6_wettstein_continuous_CGT_x_LP_PH": t6_dose,
        },
    }


# ==============================================================================
# ARM 10B: METAPSY OPEN-RCT RANDOM-EFFECTS META-ANALYSIS & SENSITIVITY SUITE
# ==============================================================================

def parse_num(val: Any) -> float | None:
    if val is None:
        return None
    s = str(val).strip().strip('"')
    if s in ("", "NA", "NaN", "nan", "NULL"):
        return None
    try:
        return float(s.replace(",", "."))
    except ValueError:
        return None


def aggregate_within_study_correlated(gs: list[float], ses: list[float], rho: float = 0.50) -> tuple[float, float]:
    """Aggregate m >= 1 comparison rows from one study assuming within-study correlation rho (Borenstein 2009)."""
    m = len(gs)
    if m == 1:
        return gs[0], ses[0]
    g_bar = float(np.mean(gs))
    vars_sum = sum(se ** 2 for se in ses)
    cov_sum = 0.0
    for i in range(m):
        for j in range(m):
            if i != j:
                cov_sum += rho * ses[i] * ses[j]
    v_agg = (vars_sum + cov_sum) / (m ** 2)
    return g_bar, math.sqrt(max(v_agg, 1e-12))


def reml_metareg(y: np.ndarray, v: np.ndarray, X: np.ndarray | None = None) -> dict[str, Any]:
    """REML random-effects pooling (X=None) or meta-regression with truncated Knapp-Hartung CIs."""
    k = len(y)
    if X is None:
        X = np.ones((k, 1), dtype=float)
    p = X.shape[1]
    if k <= p:
        raise ValueError(f"Insufficient studies k={k} for p={p} parameters")

    # DerSimonian-Laird tau^2 cross-check
    w0 = 1.0 / v
    Xw0 = X * w0[:, None]
    beta0 = np.linalg.solve(Xw0.T @ X, Xw0.T @ y)
    q_fe = float(np.sum(w0 * ((y - X @ beta0) ** 2)))
    # trace(W0 - W0 X (X' W0 X)^-1 X' W0)
    P0 = np.linalg.solve(Xw0.T @ X, Xw0.T)
    tr_denom = float(np.sum(w0) - np.trace(Xw0 @ P0))
    tau2_dl = max(0.0, (q_fe - (k - p)) / max(tr_denom, 1e-12))

    def neg2ll_reml(tau2: float) -> float:
        wt = 1.0 / (v + tau2)
        Xwt = X * wt[:, None]
        XtWX = Xwt.T @ X
        sign, logdet = np.linalg.slogdet(XtWX)
        if sign <= 0:
            return 1e18
        bt = np.linalg.solve(XtWX, Xwt.T @ y)
        res = y - X @ bt
        return float(np.sum(np.log(v + tau2)) + logdet + np.sum(wt * (res ** 2)))

    opt = optimize.minimize_scalar(neg2ll_reml, bounds=(0.0, 25.0), method="bounded")
    tau2_reml = float(opt.x) if neg2ll_reml(float(opt.x)) < neg2ll_reml(0.0) else 0.0

    wt = 1.0 / (v + tau2_reml)
    Xwt = X * wt[:, None]
    XtWX_inv = np.linalg.inv(Xwt.T @ X)
    beta = XtWX_inv @ (Xwt.T @ y)
    resid = y - X @ beta
    df = k - p
    q_hk = float(np.sum(wt * (resid ** 2)) / df)
    hk_scale = max(1.0, q_hk)  # Truncated HKSJ (Rover, Knapp, & Friede 2015)
    cov_hk = hk_scale * XtWX_inv
    se_hk = np.sqrt(np.diag(cov_hk))
    se_wald = np.sqrt(np.diag(XtWX_inv))

    t_stats = beta / se_hk
    p_vals = 2.0 * stats.t.sf(np.abs(t_stats), df=df)
    t_crit = float(stats.t.ppf(0.975, df=df))

    out: dict[str, Any] = {
        "k": int(k),
        "df": int(df),
        "tau2_reml": tau2_reml,
        "tau_reml": math.sqrt(tau2_reml),
        "tau2_dl": float(tau2_dl),
        "q_fe": q_fe,
        "i2_pct": float(max(0.0, (q_fe - (k - p)) / q_fe) * 100.0) if q_fe > 0 else 0.0,
        "q_hk_raw": q_hk,
        "coefs": [
            {
                "est": float(beta[j]),
                "se_hksj": float(se_hk[j]),
                "se_wald": float(se_wald[j]),
                "t_stat": float(t_stats[j]),
                "p_value": float(p_vals[j]),
                "ci95_hksj": [float(beta[j] - t_crit * se_hk[j]), float(beta[j] + t_crit * se_hk[j])],
            }
            for j in range(p)
        ],
    }
    if p == 1:
        est = float(beta[0])
        out["pooled_g"] = est
        out["se_hksj"] = float(se_hk[0])
        out["ci95_hksj"] = out["coefs"][0]["ci95_hksj"]
        out["p_value"] = float(p_vals[0])
        if k >= 3:
            t_pi = float(stats.t.ppf(0.975, df=k - 2))
            pi_half = t_pi * math.sqrt(tau2_reml + float(se_hk[0] ** 2))
            out["pi95"] = [float(est - pi_half), float(est + pi_half)]
        else:
            out["pi95"] = None
    return out


def egger_pet_regression(y: np.ndarray, se: np.ndarray) -> dict[str, Any]:
    """Precision-weighted Egger / PET regression: y_i = b0_PET + b1_Egger * se_i + e_i (WLS weights 1/v_i)."""
    k = len(y)
    w = 1.0 / (se ** 2)
    X = np.column_stack([np.ones(k), se])
    sw = np.sqrt(w)
    Xw = X * sw[:, None]
    yw = y * sw
    XtWX_inv = np.linalg.inv(Xw.T @ Xw)
    beta = XtWX_inv @ (Xw.T @ yw)
    resid = y - X @ beta
    s2 = max(1.0, float(np.sum(w * (resid ** 2)) / (k - 2)))
    cov = s2 * XtWX_inv
    se_b = np.sqrt(np.diag(cov))
    t_crit = float(stats.t.ppf(0.975, df=k - 2))
    return {
        "k": int(k),
        "pet_intercept_g_at_se0": float(beta[0]),
        "pet_ci95": [float(beta[0] - t_crit * se_b[0]), float(beta[0] + t_crit * se_b[0])],
        "egger_slope": float(beta[1]),
        "egger_se": float(se_b[1]),
        "egger_p_value": float(2.0 * stats.t.sf(abs(beta[1] / se_b[1]), df=k - 2)),
    }


def load_metapsy_continuous_rows(key: str, path: Path) -> list[dict[str, Any]]:
    meta = METAPSY_SOURCES[key]
    txt = path.read_text(encoding="utf-8", errors="replace")
    raw_rows = list(csv.DictReader(io.StringIO(txt), delimiter=";"))
    parsed: list[dict[str, Any]] = []
    for r in raw_rows:
        tm = str(r.get("time", "post")).strip().lower()
        if tm not in ("post", ""):
            continue
        g_raw = parse_num(r.get(".g"))
        se_raw = parse_num(r.get(".g_se"))
        n1 = parse_num(r.get("n_arm1")) or parse_num(r.get("n_change_arm1")) or parse_num(r.get("totaln_arm1")) or parse_num(r.get(".totaln_arm1"))
        n2 = parse_num(r.get("n_arm2")) or parse_num(r.get("n_change_arm2")) or parse_num(r.get("totaln_arm2")) or parse_num(r.get(".totaln_arm2"))
        if n1 is not None and n2 is not None and (n1 < 5 or n2 < 5):
            continue
        if g_raw is None or se_raw is None or se_raw <= 0:
            # Fallback to raw post means/SDs if available
            m1, s1 = parse_num(r.get("mean_arm1")), parse_num(r.get("sd_arm1"))
            m2, s2 = parse_num(r.get("mean_arm2")), parse_num(r.get("sd_arm2"))
            if None not in (m1, s1, m2, s2, n1, n2) and n1 >= 5 and n2 >= 5 and s1 > 0 and s2 > 0:
                df = n1 + n2 - 2.0
                sp = math.sqrt(((n1 - 1.0) * (s1 ** 2) + (n2 - 1.0) * (s2 ** 2)) / df)
                if sp <= 0:
                    continue
                d = (m2 - m1) / sp  # lower symptom score = better
                j_corr = 1.0 - 3.0 / (4.0 * df - 1.0)
                g_val = j_corr * d
                se_val = j_corr * math.sqrt((n1 + n2) / (n1 * n2) + (d ** 2) / (2.0 * (n1 + n2)))
            else:
                continue
        else:
            g_val = meta["sign_flip"] * g_raw
            se_val = se_raw

        study = str(r.get("study", "")).strip()
        if not study:
            continue
        arm1 = str(r.get("condition_arm1", "")).strip().lower()
        arm2 = str(r.get("condition_arm2", "")).strip().lower()
        rob_raw = str(r.get("ROB") if "ROB" in r else r.get("rob", "")).strip().lower()
        is_low_rob = rob_raw in ("low", "low risk", "4")
        is_waitlist = arm2 in ("wl", "wlc")
        is_cbt = arm1 in ("cbt", "ct")
        is_cbt_strict = arm1 == "cbt"
        is_bat = arm1 == "bat"
        is_3rd = arm1 in ("3rd", "3w")
        parsed.append({
            "dataset": key,
            "study": study,
            "study_uid": f"{key}::{study}",
            "arm1": arm1,
            "arm2": arm2,
            "is_cbt": is_cbt,
            "is_cbt_strict": is_cbt_strict,
            "is_bat": is_bat,
            "is_3rd": is_3rd,
            "is_waitlist": is_waitlist,
            "is_low_rob": is_low_rob,
            "g": g_val,
            "se": se_val,
        })
    return parsed


def collapse_by_study(rows: list[dict[str, Any]], key_fields: tuple[str, ...]) -> list[dict[str, Any]]:
    groups: dict[tuple[Any, ...], list[dict[str, Any]]] = {}
    for r in rows:
        gk = tuple(r[f] for f in key_fields)
        groups.setdefault(gk, []).append(r)
    collapsed: list[dict[str, Any]] = []
    for gk, grp in sorted(groups.items()):
        g_agg, se_agg = aggregate_within_study_correlated(
            [x["g"] for x in grp], [x["se"] for x in grp], rho=0.50
        )
        rec = dict(grp[0])
        rec["g"] = g_agg
        rec["se"] = se_agg
        rec["is_low_rob"] = all(bool(x["is_low_rob"]) for x in grp)
        rec["n_merged_rows"] = len(grp)
        collapsed.append(rec)
    return collapsed


def pool_subset(rows: list[dict[str, Any]], uid_field: str = "study_uid") -> dict[str, Any]:
    collapsed = collapse_by_study(rows, (uid_field,))
    y = np.array([r["g"] for r in collapsed], dtype=float)
    v = np.array([r["se"] ** 2 for r in collapsed], dtype=float)
    res = reml_metareg(y, v)
    res.pop("coefs", None)
    return res


def run_arm10b() -> dict[str, Any]:
    paths = ensure_metapsy_files()
    by_ds: dict[str, list[dict[str, Any]]] = {}
    for k in ("gad", "panic", "sad", "depression", "transdiag"):
        by_ds[k] = load_metapsy_continuous_rows(k, paths[k])

    raw_anx_cbt = [r for k in ("gad", "panic", "sad") for r in by_ds[k] if r["is_cbt"]]
    # Enforce strict order-independent study-level Low-RoB rule across combined anxiety disorders
    # (e.g., Roy-Byrne, 2010 rated 'some concerns' in GAD and 'low' in Panic -> non-low-RoB overall)
    anx_study_low_rob: dict[str, bool] = {}
    for r in raw_anx_cbt:
        anx_study_low_rob[r["study"]] = anx_study_low_rob.get(r["study"], True) and bool(r["is_low_rob"])
    anxiety_cbt = [{**r, "is_low_rob": anx_study_low_rob[r["study"]]} for r in raw_anx_cbt]
    dep_cbt = [r for r in by_ds["depression"] if r["is_cbt"]]
    trans_cbt = [r for r in by_ds["transdiag"] if r["is_cbt"]]

    # Descriptive strata across Anxiety, Depression, Transdiagnostic
    strata_pools: dict[str, Any] = {
        "anxiety_cbt_all": pool_subset(anxiety_cbt, "study"),
        "anxiety_cbt_waitlist": pool_subset([r for r in anxiety_cbt if r["is_waitlist"]], "study"),
        "anxiety_cbt_non_waitlist": pool_subset([r for r in anxiety_cbt if not r["is_waitlist"]], "study"),
        "anxiety_cbt_low_rob": pool_subset([r for r in anxiety_cbt if r["is_low_rob"]], "study"),
        "anxiety_cbt_non_low_rob": pool_subset([r for r in anxiety_cbt if not r["is_low_rob"]], "study"),
        "anxiety_cbt_low_rob_non_waitlist": pool_subset(
            [r for r in anxiety_cbt if r["is_low_rob"] and not r["is_waitlist"]], "study"
        ),
        "gad_cbt_all": pool_subset([r for r in by_ds["gad"] if r["is_cbt"]], "study"),
        "panic_cbt_all": pool_subset([r for r in by_ds["panic"] if r["is_cbt"]], "study"),
        "sad_cbt_all": pool_subset([r for r in by_ds["sad"] if r["is_cbt"]], "study"),
        "depression_cbt_all": pool_subset(dep_cbt, "study"),
        "depression_cbt_waitlist": pool_subset([r for r in dep_cbt if r["is_waitlist"]], "study"),
        "depression_cbt_non_waitlist": pool_subset([r for r in dep_cbt if not r["is_waitlist"]], "study"),
        "depression_cbt_low_rob": pool_subset([r for r in dep_cbt if r["is_low_rob"]], "study"),
        "depression_cbt_non_low_rob": pool_subset([r for r in dep_cbt if not r["is_low_rob"]], "study"),
        "depression_cbt_low_rob_non_waitlist": pool_subset(
            [r for r in dep_cbt if r["is_low_rob"] and not r["is_waitlist"]], "study"
        ),
        "depression_bat_all": pool_subset([r for r in by_ds["depression"] if r["is_bat"]], "study"),
        "depression_bat_low_rob": pool_subset(
            [r for r in by_ds["depression"] if r["is_bat"] and r["is_low_rob"]], "study"
        ),
        "depression_3rd_low_rob": pool_subset(
            [r for r in by_ds["depression"] if r["is_3rd"] and r["is_low_rob"]], "study"
        ),
        "transdiagnostic_cbt_all": pool_subset(trans_cbt, "study"),
        "transdiagnostic_cbt_waitlist": pool_subset([r for r in trans_cbt if r["is_waitlist"]], "study"),
        "transdiagnostic_cbt_non_waitlist": pool_subset([r for r in trans_cbt if not r["is_waitlist"]], "study"),
        "transdiagnostic_cbt_low_rob": pool_subset([r for r in trans_cbt if r["is_low_rob"]], "study"),
    }

    # Confirmatory Family (m=4, Holm-Bonferroni corrected):
    # H10B-1: Anxiety CBT Waitlist vs Non-Waitlist (study-unique across GAD+Panic+SAD; if a study has both WL and non-WL, collapse at study level prioritizing strict 1-obs-per-study by averaging within (study, is_waitlist) -> wait: PREREG mandates "every study appears at most once per meta-analytic model"!)
    # Enforce STRICT 1-row-per-study in every meta-regression!
    def strict_one_per_study_binary_mod(rows: list[dict[str, Any]], mod_field: str) -> list[dict[str, Any]]:
        by_s: dict[str, list[dict[str, Any]]] = {}
        for r in rows:
            by_s.setdefault(r["study"], []).append(r)
        out_s: list[dict[str, Any]] = []
        for s, grp in sorted(by_s.items()):
            # If a multi-arm trial had both WL and non-WL arms, keep the non-WL arm so each study enters once without discarding active/CAU controls
            vals = {bool(x[mod_field]) for x in grp}
            if len(vals) > 1:
                grp = [x for x in grp if not bool(x[mod_field])]
            g_agg, se_agg = aggregate_within_study_correlated([x["g"] for x in grp], [x["se"] for x in grp], rho=0.50)
            rec = dict(grp[0])
            rec["g"] = g_agg
            rec["se"] = se_agg
            out_s.append(rec)
        return out_s

    anx_h1 = strict_one_per_study_binary_mod(anxiety_cbt, "is_waitlist")
    X_h1 = np.column_stack([np.ones(len(anx_h1)), [float(r["is_waitlist"]) for r in anx_h1]])
    reg_h1 = reml_metareg(
        np.array([r["g"] for r in anx_h1]), np.array([r["se"] ** 2 for r in anx_h1]), X_h1
    )

    dep_h2 = strict_one_per_study_binary_mod(dep_cbt, "is_waitlist")
    X_h2 = np.column_stack([np.ones(len(dep_h2)), [float(r["is_waitlist"]) for r in dep_h2]])
    reg_h2 = reml_metareg(
        np.array([r["g"] for r in dep_h2]), np.array([r["se"] ** 2 for r in dep_h2]), X_h2
    )

    # H10B-3: Low-RoB vs Non-Low-RoB across combined unique Anxiety + Depression CBT studies
    comb_rows = []
    for r in anxiety_cbt + dep_cbt:
        rc = dict(r)
        rc["study"] = f"{ 'anx' if r['dataset'] != 'depression' else 'dep' }::{r['study']}"
        comb_rows.append(rc)
    comb_h3 = collapse_by_study(comb_rows, ("study",))
    X_h3 = np.column_stack([np.ones(len(comb_h3)), [float(r["is_low_rob"]) for r in comb_h3]])
    reg_h3 = reml_metareg(
        np.array([r["g"] for r in comb_h3]), np.array([r["se"] ** 2 for r in comb_h3]), X_h3
    )
    # Also adjusting simultaneously for Waitlist + Low-RoB as sensitivity check
    comb_h3_adj = strict_one_per_study_binary_mod(comb_rows, "is_waitlist")
    X_h3_adj = np.column_stack([
        np.ones(len(comb_h3_adj)),
        [float(r["is_low_rob"]) for r in comb_h3_adj],
        [float(r["is_waitlist"]) for r in comb_h3_adj],
    ])
    reg_h3_adj = reml_metareg(
        np.array([r["g"] for r in comb_h3_adj]), np.array([r["se"] ** 2 for r in comb_h3_adj]), X_h3_adj
    )

    # H10B-4: Low-RoB Depression RCTs: CBT vs Behavioral Activation adjusting for Waitlist
    dep_low_cbt_bat = [
        r for r in by_ds["depression"] if r["is_low_rob"] and (r["is_cbt_strict"] or r["is_bat"])
    ]
    # Enforce 1 obs per study (if a multi-arm head-to-head trial had both CBT vs ctrl and BAT vs ctrl, drop or keep separate? PREREG says every study appears at most once; track how many overlap)
    by_s_h4: dict[str, list[dict[str, Any]]] = {}
    for r in dep_low_cbt_bat:
        by_s_h4.setdefault(r["study"], []).append(r)
    n_both_cbt_bat = 0
    h4_unique: list[dict[str, Any]] = []
    for s, grp in sorted(by_s_h4.items()):
        arms = {x["arm1"] for x in grp}
        if len(arms) > 1:
            n_both_cbt_bat += 1
            continue  # Exclude shared-control multi-arm trials from independent two-group meta-regression
        grp_u = strict_one_per_study_binary_mod(grp, "is_waitlist")
        h4_unique.extend(grp_u)
    X_h4 = np.column_stack([
        np.ones(len(h4_unique)),
        [float(r["is_cbt_strict"]) for r in h4_unique],
        [float(r["is_waitlist"]) for r in h4_unique],
    ])
    reg_h4 = reml_metareg(
        np.array([r["g"] for r in h4_unique]), np.array([r["se"] ** 2 for r in h4_unique]), X_h4
    )

    conf_raw_ps = [
        reg_h1["coefs"][1]["p_value"],
        reg_h2["coefs"][1]["p_value"],
        reg_h3["coefs"][1]["p_value"],
        reg_h4["coefs"][1]["p_value"],
    ]
    conf_holm_ps = exp07.holm_bonferroni(conf_raw_ps)

    confirmatory = {
        "H10B_1_anxiety_waitlist_inflation": {
            "k_unique_studies": reg_h1["k"],
            "n_waitlist": int(sum(r["is_waitlist"] for r in anx_h1)),
            "n_non_waitlist": int(sum(not r["is_waitlist"] for r in anx_h1)),
            "delta_g_waitlist_minus_nonwl": reg_h1["coefs"][1]["est"],
            "ci95_hksj": reg_h1["coefs"][1]["ci95_hksj"],
            "p_value": conf_raw_ps[0],
            "p_holm4": conf_holm_ps[0],
        },
        "H10B_2_depression_waitlist_inflation": {
            "k_unique_studies": reg_h2["k"],
            "n_waitlist": int(sum(r["is_waitlist"] for r in dep_h2)),
            "n_non_waitlist": int(sum(not r["is_waitlist"] for r in dep_h2)),
            "delta_g_waitlist_minus_nonwl": reg_h2["coefs"][1]["est"],
            "ci95_hksj": reg_h2["coefs"][1]["ci95_hksj"],
            "p_value": conf_raw_ps[1],
            "p_holm4": conf_holm_ps[1],
        },
        "H10B_3_low_rob_attenuation_anx_dep": {
            "k_unique_studies": reg_h3["k"],
            "n_low_rob": int(sum(r["is_low_rob"] for r in comb_h3)),
            "n_non_low_rob": int(sum(not r["is_low_rob"] for r in comb_h3)),
            "delta_g_low_minus_nonlow": reg_h3["coefs"][1]["est"],
            "ci95_hksj": reg_h3["coefs"][1]["ci95_hksj"],
            "p_value": conf_raw_ps[2],
            "p_holm4": conf_holm_ps[2],
            "waitlist_adjusted_delta_g_low_rob": reg_h3_adj["coefs"][1]["est"],
            "waitlist_adjusted_ci95_hksj": reg_h3_adj["coefs"][1]["ci95_hksj"],
            "waitlist_adjusted_p_value": reg_h3_adj["coefs"][1]["p_value"],
        },
        "H10B_4_low_rob_cbt_vs_bat_parity": {
            "k_unique_disjoint_studies": reg_h4["k"],
            "n_excluded_shared_multiarm": n_both_cbt_bat,
            "n_cbt_low_rob": int(sum(r["is_cbt_strict"] for r in h4_unique)),
            "n_bat_low_rob": int(sum(r["is_bat"] for r in h4_unique)),
            "delta_g_cbt_minus_bat_adj_wl": reg_h4["coefs"][1]["est"],
            "ci95_hksj": reg_h4["coefs"][1]["ci95_hksj"],
            "p_value": conf_raw_ps[3],
            "p_holm4": conf_holm_ps[3],
        },
    }

    # Secondary: Egger / PET small-study regression
    anx_u = collapse_by_study(anxiety_cbt, ("study",))
    dep_u = collapse_by_study(dep_cbt, ("study",))
    small_study = {
        "anxiety_cbt": egger_pet_regression(
            np.array([r["g"] for r in anx_u]), np.array([r["se"] for r in anx_u])
        ),
        "depression_cbt": egger_pet_regression(
            np.array([r["g"] for r in dep_u]), np.array([r["se"] for r in dep_u])
        ),
    }

    # Secondary: Trial-Level Absolute Response Rates (data-total-response: 8-disorder database, 7 disorders with CBT rows)
    resp_txt = paths["response"].read_text(encoding="utf-8", errors="replace")
    resp_rows = list(csv.DictReader(io.StringIO(resp_txt), delimiter=";"))
    all_db_disorders = sorted({str(r.get("disorder", "")).strip() for r in resp_rows if str(r.get("disorder", "")).strip()})
    raw_cbt_resp = [r for r in resp_rows if str(r.get("therapy", "")).strip() == "Cognitive Behavior Therapy"]
    # Remove exact duplicate rows (e.g., duplicated Spence, 2011 PTSD entry)
    seen_exact: set[tuple[str, ...]] = set()
    cbt_resp: list[dict[str, Any]] = []
    for r in raw_cbt_resp:
        ek = (
            str(r.get("disorder", "")).strip(),
            str(r.get("study", "")).strip(),
            str(r.get("study.es", "")).strip(),
            str(r.get("improved.ig", "")).strip(),
            str(r.get("n.ig", "")).strip(),
            str(r.get("improved.cg", "")).strip(),
            str(r.get("n.cg", "")).strip(),
        )
        if ek not in seen_exact:
            seen_exact.add(ek)
            cbt_resp.append(r)
    cbt_disorders = sorted({str(r.get("disorder", "")).strip() for r in cbt_resp if str(r.get("disorder", "")).strip()})
    # Strict cross-disorder Low-RoB rule per unique study label
    resp_study_low_rob: dict[str, bool] = {}
    for r in cbt_resp:
        st_lbl = str(r.get("study", "")).strip()
        is_lr = str(r.get("rob", "")).strip().lower() == "low"
        resp_study_low_rob[st_lbl] = resp_study_low_rob.get(st_lbl, True) and is_lr

    def pool_response_rate(
        rlist: list[dict[str, Any]], arm_prefix: str = "ig", group_by_study_only: bool = True
    ) -> dict[str, Any]:
        # Group by unique study label (enforcing 1-obs-per-study across disorders) or (disorder, study)
        by_grp: dict[Any, list[tuple[float, float, int, int, str]]] = {}
        by_ds_counts: dict[tuple[str, str], list[tuple[int, int]]] = {}
        study_dis_pairs: set[tuple[str, str]] = set()
        for r in rlist:
            pl = parse_num(r.get(f"plogit.{arm_prefix}"))
            se = parse_num(r.get(f"se.plogit.{arm_prefix}"))
            imp = parse_num(r.get(f"improved.{arm_prefix}"))
            n_tot = parse_num(r.get(f"n.{arm_prefix}"))
            if None in (pl, se, imp, n_tot) or se <= 0 or n_tot <= 0:
                continue
            dis_s = str(r.get("disorder", "")).strip()
            st_s = str(r.get("study", "")).strip()
            es_s = str(r.get("study.es", "")).strip()
            study_dis_pairs.add((dis_s, st_s))
            gkey: Any = st_s if group_by_study_only else (dis_s, st_s)
            imp_i, n_i = int(round(imp)), int(round(n_tot))
            by_grp.setdefault(gkey, []).append((pl, se, imp_i, n_i, es_s))
            by_ds_counts.setdefault((dis_s, st_s), []).append((imp_i, n_i))
        pls, vs = [], []
        for _, items in sorted(by_grp.items()):
            pl_a, se_a = aggregate_within_study_correlated(
                [x[0] for x in items], [x[1] for x in items], rho=0.50
            )
            pls.append(pl_a)
            vs.append(se_a ** 2)
        tot_imp, tot_n = 0, 0
        for _, cnts in sorted(by_ds_counts.items()):
            if arm_prefix == "cg" and len(cnts) > 1 and len(set(cnts)) == 1:
                # Shared unsplit control arm repeated across multiple CBT sub-arms within the same trial
                tot_imp += cnts[0][0]
                tot_n += cnts[0][1]
            else:
                tot_imp += sum(c[0] for c in cnts)
                tot_n += sum(c[1] for c in cnts)
        meta_l = reml_metareg(np.array(pls), np.array(vs))
        inv_logit = lambda z: float(1.0 / (1.0 + math.exp(-z)))
        return {
            "k_studies": meta_l["k"],
            "k_study_disorder_pairs": len(study_dis_pairs),
            "raw_events": tot_imp,
            "raw_n": tot_n,
            "pooled_rate": inv_logit(meta_l["pooled_g"]),
            "ci95_hksj": [inv_logit(meta_l["ci95_hksj"][0]), inv_logit(meta_l["ci95_hksj"][1])],
            "i2_pct": meta_l["i2_pct"],
        }

    low_rob_cbt_resp = [r for r in cbt_resp if resp_study_low_rob[str(r.get("study", "")).strip()]]
    response_summary: dict[str, Any] = {
        "n_database_disorders": len(all_db_disorders),
        "n_cbt_disorders": len(cbt_disorders),
        "cbt_disorders": cbt_disorders,
        "cbt_all_8disorders_ig": pool_response_rate(cbt_resp, "ig", group_by_study_only=True),
        "cbt_all_8disorders_cg": pool_response_rate(cbt_resp, "cg", group_by_study_only=True),
        "cbt_low_rob_8disorders_ig": pool_response_rate(low_rob_cbt_resp, "ig", group_by_study_only=True),
        "cbt_low_rob_8disorders_cg": pool_response_rate(low_rob_cbt_resp, "cg", group_by_study_only=True),
        "by_disorder_cbt_ig": {},
    }
    for dis in cbt_disorders:
        sub_d = [r for r in cbt_resp if str(r.get("disorder", "")).strip() == dis]
        if len(sub_d) >= 4:
            response_summary["by_disorder_cbt_ig"][dis] = pool_response_rate(sub_d, "ig", group_by_study_only=False)

    return {
        "sources": METAPSY_SOURCES,
        "confirmatory_holm4": confirmatory,
        "strata_reml_hksj": strata_pools,
        "small_study_egger_pet": small_study,
        "response_rates_8disorders": response_summary,
    }


def render_figure(arm_a: dict[str, Any], arm_b: dict[str, Any]) -> None:
    """Render 2-panel aggregate vector figure (0 individual participant points)."""
    FIG_OUT.parent.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 8.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })
    fig, axes = plt.subplots(2, 1, figsize=(6.6, 8.8), dpi=300, gridspec_kw={"hspace": 0.44})

    # Panel A: Arm 10A TOST 90% CIs on partial r vs +/-0.10 and +/-0.20 equivalence bounds
    ax = axes[0]
    tost_items = [
        ("Planning × group\nCBT vs medication (n=694)", "T1_pips_icbt_vs_antidep_AD"),
        ("Planning slope\nWithin internet CBT (n=611)", "T2_pips_within_icbt_AD"),
        ("Productivity × group\nQuality of life (n=558)", "T5_wettstein_Total_x_LP"),
        ("Productivity × group\nPsychological health (n=558)", "T6_wettstein_PH_x_LP"),
    ]
    ax.axvspan(-0.10, 0.10, color="#2ecc71", alpha=0.14, label="Inner margin (|r| < 0.10)")
    ax.axvspan(-0.20, -0.10, color="#f1c40f", alpha=0.12, label="Outer margin (|r| < 0.20)")
    ax.axvspan(0.10, 0.20, color="#f1c40f", alpha=0.12)
    ax.axvline(0.0, color="#444444", lw=0.8, ls="--")
    for bd in (-0.20, -0.10, 0.10, 0.20):
        ax.axvline(bd, color="#7f8c8d", lw=0.6, ls=":")

    y_pos = np.arange(len(tost_items))[::-1]
    for yp, (lbl, key) in zip(y_pos, tost_items):
        rec = arm_a["A1_tost_equivalence_holm4"][key]
        r_est = rec["partial_r"]
        lo, hi = rec["ci90_partial_r_fisher"]
        p10 = rec["tost_partial_r"]["delta_0.10"]["p_tost_holm4"]
        p20 = rec["tost_partial_r"]["delta_0.20"]["p_tost_holm4"]
        ax.errorbar(
            r_est, yp, xerr=[[r_est - lo], [hi - r_est]],
            fmt="o", color="#1f4e79", markersize=5.5, elinewidth=1.8, capsize=3.5,
        )
        p20_text = "<.001" if p20 < .001 else f"={p20:.3f}"
        tag = f"r={r_est:+.03f} [{lo:+.03f}, {hi:+.03f}]\np(.10)={p10:.3f}, p(.20){p20_text}"
        ax.text(max(hi + 0.012, 0.214), yp, tag, va="center", fontsize=7.1, color="#222222")

    ax.set_yticks(y_pos)
    ax.set_yticklabels([x[0] for x in tost_items], fontsize=7.8)
    ax.set_xlim(-0.23, 0.50)
    ax.set_ylim(-0.55, len(tost_items) - 0.15)
    ax.set_xlabel("Partial correlation (90% interval)")
    ax.set_title("A. Observational associations and equivalence tests", fontsize=9.2, fontweight="bold")
    ax.legend(frameon=True, facecolor="white", edgecolor="none", framealpha=0.90, loc="upper left", fontsize=6.9)

    # Panel B: Arm 10B Study-Unique Metapsy Open-RCT REML+HKSJ Forest Plot
    ax = axes[1]
    st = arm_b["strata_reml_hksj"]
    forest_rows = [
        ("Anxiety, waitlist", st["anxiety_cbt_waitlist"], "#c0392b"),
        ("Anxiety, other controls", st["anxiety_cbt_non_waitlist"], "#2980b9"),
        ("Anxiety (low risk, no waitlist)", st["anxiety_cbt_low_rob_non_waitlist"], "#1f4e79"),
        ("Depression, waitlist", st["depression_cbt_waitlist"], "#c0392b"),
        ("Depression, other controls", st["depression_cbt_non_waitlist"], "#2980b9"),
        ("Depression (low risk, no waitlist)", st["depression_cbt_low_rob_non_waitlist"], "#1f4e79"),
        ("Depression, low risk, CBT", st["depression_cbt_low_rob"], "#16a085"),
        ("Depression, low risk, activation", st["depression_bat_low_rob"], "#27ae60"),
        ("Transdiagnostic CBT (low risk)", st["transdiagnostic_cbt_low_rob"], "#8e44ad"),
    ]
    yp_b = np.arange(len(forest_rows))[::-1]
    ax.axvline(0.0, color="#444444", lw=0.8, ls="--")
    for yp, (lbl, rec, col) in zip(yp_b, forest_rows):
        g_e = rec["pooled_g"]
        lo, hi = rec["ci95_hksj"]
        ax.errorbar(
            g_e, yp, xerr=[[g_e - lo], [hi - g_e]],
            fmt="s", color=col, markersize=5.0, elinewidth=1.7, capsize=3.0,
        )
        ax.text(
            hi + 0.03, yp,
            f"g={g_e:.2f} [{lo:.2f}, {hi:.2f}] (k={rec['k']})",
            va="center", fontsize=7.2, color="#222222",
        )

    ax.set_yticks(yp_b)
    ax.set_yticklabels([x[0] for x in forest_rows], fontsize=7.8)
    # Include the lower whisker of every stored interval, even when it crosses zero.
    lower = min(row["ci95_hksj"][0] for _, row, _ in forest_rows)
    upper = max(row["ci95_hksj"][1] for _, row, _ in forest_rows)
    ax.set_xlim(min(-0.08, lower - 0.08), max(1.85, upper + 0.80))
    ax.set_ylim(-0.6, len(forest_rows) - 0.3)
    ax.set_xlabel("Pooled Hedges’ g (95% interval)")
    ax.set_title("B. Trial effects by comparator and risk of bias", fontsize=9.2, fontweight="bold")

    fig.savefig(FIG_OUT, bbox_inches="tight", metadata={"CreationDate": None})
    plt.close(fig)


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    arm_a = run_arm10a()
    arm_b = run_arm10b()
    render_figure(arm_a, arm_b)

    summary = {
        "experiment": "10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026",
        "prereg_commit": "2f77c53fac8142e7f74b39985be2243f3d21494f",
        "arm10a_observational_ipd_sensitivity": arm_a,
        "arm10b_metapsy_open_rct_sensitivity": arm_b,
    }
    out_json = RESULTS_DIR / "public_sensitivity_summary.json"
    out_json.write_text(json.dumps(summary, indent=2) + "\n")

    print("=== EXPERIMENT 10A: TOST EQUIVALENCE & OVERLAP WEIGHTING ===")
    for k, v in arm_a["A1_tost_equivalence_holm4"].items():
        print(
            f"  {k}: r={v['partial_r']:+.4f} 90%CI={ [round(x,4) for x in v['ci90_partial_r_fisher']] } "
            f"TOST_r(.10) p_Holm={v['tost_partial_r']['delta_0.10']['p_tost_holm4']:.4g} "
            f"TOST_r(.20) p_Holm={v['tost_partial_r']['delta_0.20']['p_tost_holm4']:.4g} | "
            f"beta_std={v['beta_std']:+.4f} 90%CI={ [round(x,4) for x in v['ci90_beta_std_hc3']] } "
            f"min_equiv90_b={v['min_detectable_equiv_beta_std_90']:.3f}"
        )
    print("\n  Overlap Weighting (A2):")
    for k, v in arm_a["A2_overlap_weighted_holm3"].items():
        print(
            f"    {k}: n={v['n']} max_SMD {v['max_abs_smd_pre']:.3f} -> {v['max_abs_smd_post']:.2e} | "
            f"est={v['estimate']:+.4f} CI95={[round(x,3) for x in v['ci95_hc3']]} p={v['p_value']:.3f} p_Holm={v['p_holm3']:.3f}"
        )
    print("\n  Bottom-Quartile Tail <= P25 (A3):")
    for k, v in arm_a["A3_bottom_quartile_tail_holm4"].items():
        print(f"    {k}: n={v['n']} est={v['estimate']:+.4f} p={v['p_value']:.3f} p_Holm={v['p_holm4']:.3f}")

    print("\n=== EXPERIMENT 10B: METAPSY OPEN-RCT CONFIRMATORY & STRATA ===")
    print(json.dumps(arm_b["confirmatory_holm4"], indent=2))
    print("\n  Key Strata (REML + HKSJ):")
    for k in (
        "anxiety_cbt_all", "anxiety_cbt_waitlist", "anxiety_cbt_non_waitlist",
        "anxiety_cbt_low_rob", "anxiety_cbt_low_rob_non_waitlist",
        "depression_cbt_all", "depression_cbt_waitlist", "depression_cbt_non_waitlist",
        "depression_cbt_low_rob", "depression_cbt_low_rob_non_waitlist",
        "depression_bat_low_rob", "transdiagnostic_cbt_all", "transdiagnostic_cbt_low_rob",
    ):
        s = arm_b["strata_reml_hksj"][k]
        print(f"    {k:36s}: k={s['k']:3d} g={s['pooled_g']:.3f} HKSJ95={[round(x,3) for x in s['ci95_hksj']]} I2={s['i2_pct']:.1f}% PI95={[round(x,3) for x in s['pi95']] if s['pi95'] else None}")
    print("\n  Small-study Egger/PET:", json.dumps(arm_b["small_study_egger_pet"], indent=2))
    print("\n  8-Disorder CBT Response Rates:", json.dumps(arm_b["response_rates_8disorders"], indent=2))


if __name__ == "__main__":
    if sys.argv[1:] == ["--figure-only"]:
        saved = json.loads((RESULTS_DIR / "public_sensitivity_summary.json").read_text())
        render_figure(saved["arm10a_observational_ipd_sensitivity"],
                      saved["arm10b_metapsy_open_rct_sensitivity"])
    elif sys.argv[1:]:
        raise SystemExit("Usage: run_public_sensitivity_checks.py [--figure-only]")
    else:
        main()
