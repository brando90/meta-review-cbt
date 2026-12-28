#!/usr/bin/env python3
"""Experiment 07: Empirical Open-Data IPD Secondary Moderation Analyses.

Downloads (if not cached in _build/exp07_cache/) and verifies SHA-256 checksums of
two peer-reviewed, open-access adult clinical datasets hosted on OSF:
  1. Donegan et al. (2025), Translational Psychiatry, 10.1038/s41398-025-03722-8
     OSF: https://osf.io/6pztf/ (PIPS longitudinal cohort: N=781 adults across
     iCBT [n=611], Antidepressant [n=83], and Control [n=87] with baseline
     Two-Step Task model-based executive planning and 4-week AD/CIT/SW outcomes).
  2. Wettstein et al. (2026), PLOS ONE, 10.1371/journal.pone.0356825
     OSF: https://doi.org/10.17605/OSF.IO/Q4CNM (Adult ADHD clinical cohort:
     N=620 exported rows [from 627 invited in the parent study; 159 followed up
     at 4-8y] in CBT+Medication+Psychoeducation [n=297] vs. Medication+
     Psychoeducation only [n=323], with baseline AAQoL Life Productivity [LP],
     Psychological Health [PH], total QoL, post-treatment, 4-8y follow-up, and
     CBT session count [CGT]).

Important scope caveats:
  - Both open datasets are observational multi-arm cohorts, NOT randomized trials.
  - These analyses test three treatment-by-proxy interactions (T1, T5, T6) and one
    within-iCBT prognostic slope (T2) across n=1,252 distinct participants (N=1,401
    total cohort records). They corroborate and extend Donegan et al.'s (2025)
    primary null moderation test, do not establish statistical equivalence, and do
    not directly test randomized component-specific predictions P1 and P4.
  - Zero individual participant rows or individual scatter coordinates are written
    to tracked repository outputs or figures (decile-binned means +/- SE only).
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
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
CACHE_DIR = REPO / "_build" / "exp07_cache"
RESULTS_DIR = EXP_DIR / "results"
FIG_OUT = REPO / "latex" / "figures" / "fig3_ipd_moderation.pdf"

SOURCES = {
    "pips_pid_descriptives.csv": {
        "url": "https://osf.io/download/sma6u/",
        "sha256": "97245d6c1a0dc74f3c1fb21af99386049cac0d8f713119c67f524510930c58d5",
    },
    "pips_all_data_long.csv": {
        "url": "https://osf.io/download/e3n2r/",
        "sha256": "36c15e2c329e9914d8a266925aa0b71f98386bb0a17764f898ecf41ba6e66929",
    },
    "wettstein_AAQoL_CBT_dataset_2026.csv": {
        "url": "https://osf.io/download/zutxn/",
        "sha256": "1e3415f3dbcc1a0255b46d8f107eb58fa74dd4b42670643d82b39a9a47322cab",
    },
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_cached_files() -> dict[str, Path]:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    paths: dict[str, Path] = {}
    for fname, meta in SOURCES.items():
        path = CACHE_DIR / fname
        if not path.exists():
            req = urllib.request.Request(meta["url"], headers={"User-Agent": "meta-review-cbt/1.0"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                path.write_bytes(resp.read())
        digest = sha256_file(path)
        if digest != meta["sha256"]:
            raise RuntimeError(f"SHA-256 mismatch for {fname}: expected {meta['sha256']}, got {digest}")
        paths[fname] = path
    return paths


def compute_twostep_indices(trials: pd.DataFrame) -> dict[str, float]:
    """Compute baseline model-based and model-free indices for one participant."""
    valid = trials.dropna(subset=["stay", "rew", "trans"])
    n_valid = len(valid)
    if n_valid == 0:
        return {"n_valid": 0, "mbi_prob": np.nan, "mfi_prob": np.nan, "mbi_logit": np.nan, "stay_rate": np.nan}

    stay = valid["stay"].to_numpy(dtype=float)
    rew = valid["rew"].to_numpy(dtype=float)
    trans = valid["trans"].to_numpy(dtype=float)

    cells = {}
    for r in (1.0, -1.0):
        for t in (1.0, -1.0):
            mask = (rew == r) & (trans == t)
            cells[(r, t)] = np.nan if mask.sum() == 0 else float(stay[mask].mean())

    if any(np.isnan(v) for v in cells.values()):
        mbi_prob = np.nan
        mfi_prob = np.nan
    else:
        mbi_prob = (cells[(1.0, 1.0)] - cells[(1.0, -1.0)]) - (cells[(-1.0, 1.0)] - cells[(-1.0, -1.0)])
        mfi_prob = 0.5 * ((cells[(1.0, 1.0)] + cells[(1.0, -1.0)]) - (cells[(-1.0, 1.0)] + cells[(-1.0, -1.0)]))

    # L2-regularized logistic regression (lambda=1.0 on non-intercept weights)
    X = np.column_stack([np.ones(n_valid), rew, trans, rew * trans])
    lam = 1.0

    def nll_and_grad(w: np.ndarray) -> tuple[float, np.ndarray]:
        z = np.clip(X @ w, -30.0, 30.0)
        p = 1.0 / (1.0 + np.exp(-z))
        loss = float(np.sum(np.logaddexp(0.0, z) - stay * z) + 0.5 * lam * np.sum(w[1:] ** 2))
        grad = X.T @ (p - stay)
        grad[1:] += lam * w[1:]
        return loss, grad

    res = optimize.minimize(nll_and_grad, np.zeros(4), jac=True, method="BFGS")
    mbi_logit = float(res.x[3]) if res.success else np.nan
    return {
        "n_valid": int(n_valid),
        "mbi_prob": float(mbi_prob) if not np.isnan(mbi_prob) else np.nan,
        "mfi_prob": float(mfi_prob) if not np.isnan(mfi_prob) else np.nan,
        "mbi_logit": mbi_logit,
        "stay_rate": float(stay.mean()),
    }


def ols_hc3(
    df: pd.DataFrame,
    y_col: str,
    x_cols: list[str],
    target_term: str,
    n_boot: int = 5000,
    seed: int = 20261228,
) -> dict[str, Any]:
    """Fit OLS with HC3 robust SEs, residualized partial Pearson r, t-based nominal MDES, and bootstrap CI."""
    sub = df[[y_col] + x_cols].dropna().copy()
    n = len(sub)
    y = sub[y_col].to_numpy(dtype=float)
    X = np.column_stack([np.ones(n)] + [sub[c].to_numpy(dtype=float) for c in x_cols])
    names = ["intercept"] + x_cols
    k = X.shape[1]
    df_resid = n - k

    XtX_inv = np.linalg.inv(X.T @ X)
    beta = XtX_inv @ (X.T @ y)
    resid = y - X @ beta
    hat = np.einsum("ij,jk,ik->i", X, XtX_inv, X)
    scale = (resid / np.maximum(1.0 - hat, 1e-8)) ** 2
    cov_hc3 = XtX_inv @ (X.T * scale) @ X @ XtX_inv
    se_hc3 = np.sqrt(np.diag(cov_hc3))

    idx = names.index(target_term)
    est = float(beta[idx])
    se = float(se_hc3[idx])
    t_stat = est / se
    p_val = float(2.0 * stats.t.sf(abs(t_stat), df=df_resid))
    t_crit = float(stats.t.ppf(0.975, df=df_resid))
    ci_low = est - t_crit * se
    ci_high = est + t_crit * se

    # True ordinary partial Pearson r via FWL residualization on all other columns
    other_cols = [j for j in range(k) if j != idx]
    X_other = X[:, other_cols]
    Q_other, _ = np.linalg.qr(X_other)
    y_res = y - Q_other @ (Q_other.T @ y)
    x_res = X[:, idx] - Q_other @ (Q_other.T @ X[:, idx])
    partial_r = float(np.corrcoef(y_res, x_res)[0, 1])
    r_equiv_hc3 = float(np.sign(t_stat) * math.sqrt((t_stat ** 2) / (t_stat ** 2 + df_resid)))

    ss_res = float(np.sum(resid ** 2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else np.nan
    y_sd = float(np.std(y, ddof=1))

    # Nominal unadjusted 80%-power sensitivity threshold using Student-t quantiles
    mdes_80 = float((stats.t.ppf(0.975, df=df_resid) + stats.t.ppf(0.80, df=df_resid)) * se)
    mdes_80_sd = float(mdes_80 / y_sd) if y_sd > 0 else np.nan

    rng = np.random.default_rng(seed)
    boot_ests = np.empty(n_boot, dtype=float)
    for b in range(n_boot):
        draw = rng.integers(0, n, size=n)
        Xb = X[draw]
        yb = y[draw]
        try:
            bb = np.linalg.lstsq(Xb, yb, rcond=None)[0]
            boot_ests[b] = bb[idx]
        except np.linalg.LinAlgError:
            boot_ests[b] = np.nan
    boot_valid = boot_ests[~np.isnan(boot_ests)]
    boot_ci = [float(np.percentile(boot_valid, 2.5)), float(np.percentile(boot_valid, 97.5))]

    return {
        "n": int(n),
        "df_resid": int(df_resid),
        "outcome_sd": y_sd,
        "target_term": target_term,
        "estimate": est,
        "se_hc3": se,
        "t_stat": float(t_stat),
        "p_value": p_val,
        "ci95_hc3": [float(ci_low), float(ci_high)],
        "ci95_boot": boot_ci,
        "partial_r": partial_r,
        "r_equiv_hc3": r_equiv_hc3,
        "r2": float(r2),
        "mdes_80": mdes_80,
        "mdes_80_outcome_sd": mdes_80_sd,
        "all_coefs": {
            names[i]: {
                "est": float(beta[i]),
                "se_hc3": float(se_hc3[i]),
                "p_hc3": float(2.0 * stats.t.sf(abs(beta[i] / se_hc3[i]), df=df_resid)),
            }
            for i in range(k)
        },
    }


def holm_bonferroni(p_values: list[float]) -> list[float]:
    m = len(p_values)
    order = sorted(range(m), key=lambda i: p_values[i])
    adjusted = [0.0] * m
    running_max = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, p_values[idx] * (m - rank))
        running_max = max(running_max, val)
        adjusted[idx] = running_max
    return adjusted


def zscore(s: pd.Series) -> pd.Series:
    return (s - s.mean()) / s.std(ddof=1)


def analyze_pips(paths: dict[str, Path]) -> tuple[dict[str, Any], pd.DataFrame]:
    desc = pd.read_csv(paths["pips_pid_descriptives.csv"])
    long_df = pd.read_csv(
        paths["pips_all_data_long.csv"],
        usecols=["pid", "session", "treatment_group", "stay", "rew", "trans", "SW"],
    )

    sw_df = long_df.groupby(["pid", "session"], as_index=False)["SW"].first()
    desc = desc.merge(sw_df, on=["pid", "session"], how="left")

    base = desc[desc["session"] == "baseline"].copy().rename(
        columns={"AD": "AD_base", "CIT": "CIT_base", "SW": "SW_base"}
    )
    fu = desc[desc["session"] == "follow-up"][["pid", "AD", "CIT", "SW"]].rename(
        columns={"AD": "AD_fu", "CIT": "CIT_fu", "SW": "SW_fu"}
    )
    wide = base.merge(fu, on="pid", how="inner")
    wide["AD_change"] = wide["AD_base"] - wide["AD_fu"]  # positive = improvement
    wide["CIT_change"] = wide["CIT_base"] - wide["CIT_fu"]
    wide["SW_change"] = wide["SW_base"] - wide["SW_fu"]

    bl_trials = long_df[long_df["session"] == "baseline"]
    mb_rows = []
    for pid, grp in bl_trials.groupby("pid", sort=False):
        rec = compute_twostep_indices(grp)
        rec["pid"] = pid
        mb_rows.append(rec)
    mb_df = pd.DataFrame(mb_rows)
    wide = wide.merge(mb_df, on="pid", how="left")

    grp_summary = {}
    for g, sub in wide.groupby("treatment_group"):
        valid_mb = sub["mbi_prob"].dropna()
        grp_summary[str(g)] = {
            "n_total": int(len(sub)),
            "n_valid_mbi_prob": int(len(valid_mb)),
            "mbi_prob_mean": float(valid_mb.mean()),
            "mbi_prob_sd": float(valid_mb.std(ddof=1)),
            "mbi_logit_mean": float(sub["mbi_logit"].dropna().mean()),
            "AD_base_mean": float(sub["AD_base"].mean()),
            "AD_fu_mean": float(sub["AD_fu"].mean()),
            "AD_fu_sd": float(sub["AD_fu"].std(ddof=1)),
            "AD_change_mean": float(sub["AD_change"].mean()),
            "AD_change_sd": float(sub["AD_change"].std(ddof=1)),
            "CIT_change_mean": float(sub["CIT_change"].mean()),
        }

    tests: dict[str, Any] = {}

    # T1 (Primary interaction): iCBT vs Antidepressant moderation on 4-week AD_fu
    sub_ta = wide[wide["treatment_group"].isin(["iCBT", "Antidepressant"])].copy()
    sub_ta["is_iCBT"] = (sub_ta["treatment_group"] == "iCBT").astype(float)
    sub_ta["z_mbi_prob_sub"] = zscore(sub_ta["mbi_prob"])
    sub_ta["z_mbi_logit_sub"] = zscore(sub_ta["mbi_logit"])
    sub_ta["z_mfi_prob_sub"] = zscore(sub_ta["mfi_prob"])
    sub_ta["icbt_x_mbi_prob"] = sub_ta["is_iCBT"] * sub_ta["z_mbi_prob_sub"]
    sub_ta["icbt_x_mbi_logit"] = sub_ta["is_iCBT"] * sub_ta["z_mbi_logit_sub"]
    sub_ta["icbt_x_mfi_prob"] = sub_ta["is_iCBT"] * sub_ta["z_mfi_prob_sub"]

    tests["T1_pips_icbt_vs_antidep_AD_prob"] = ols_hc3(
        sub_ta,
        "AD_fu",
        ["AD_base", "is_iCBT", "z_mbi_prob_sub", "icbt_x_mbi_prob", "age", "sex", "education"],
        "icbt_x_mbi_prob",
    )
    tests["T1s_pips_icbt_vs_antidep_AD_logit"] = ols_hc3(
        sub_ta,
        "AD_fu",
        ["AD_base", "is_iCBT", "z_mbi_logit_sub", "icbt_x_mbi_logit", "age", "sex", "education"],
        "icbt_x_mbi_logit",
    )
    tests["T1u_pips_icbt_vs_antidep_AD_unadj"] = ols_hc3(
        sub_ta,
        "AD_fu",
        ["AD_base", "is_iCBT", "z_mbi_prob_sub", "icbt_x_mbi_prob"],
        "icbt_x_mbi_prob",
    )
    tests["T1c_pips_icbt_vs_antidep_AD_mfi_ctrl"] = ols_hc3(
        sub_ta,
        "AD_fu",
        ["AD_base", "is_iCBT", "z_mfi_prob_sub", "icbt_x_mfi_prob", "age", "sex", "education"],
        "icbt_x_mfi_prob",
    )
    tests["T4a_pips_icbt_vs_antidep_CIT_prob"] = ols_hc3(
        sub_ta,
        "CIT_fu",
        ["CIT_base", "is_iCBT", "z_mbi_prob_sub", "icbt_x_mbi_prob", "age", "sex", "education"],
        "icbt_x_mbi_prob",
    )

    # T2 (Primary within-arm prognostic slope): Within-iCBT (N=611) baseline MBI -> 4-week AD_fu
    sub_icbt = wide[wide["treatment_group"] == "iCBT"].copy()
    sub_icbt["z_mbi_prob_icbt"] = zscore(sub_icbt["mbi_prob"])
    sub_icbt["z_mbi_logit_icbt"] = zscore(sub_icbt["mbi_logit"])
    tests["T2_pips_within_icbt_AD_prob"] = ols_hc3(
        sub_icbt,
        "AD_fu",
        ["AD_base", "z_mbi_prob_icbt", "age", "sex", "education"],
        "z_mbi_prob_icbt",
    )
    tests["T2s_pips_within_icbt_AD_logit"] = ols_hc3(
        sub_icbt,
        "AD_fu",
        ["AD_base", "z_mbi_logit_icbt", "age", "sex", "education"],
        "z_mbi_logit_icbt",
    )
    tests["T4b_pips_within_icbt_CIT_prob"] = ols_hc3(
        sub_icbt,
        "CIT_fu",
        ["CIT_base", "z_mbi_prob_icbt", "age", "sex", "education"],
        "z_mbi_prob_icbt",
    )
    tests["T4c_pips_within_icbt_SW_prob"] = ols_hc3(
        sub_icbt,
        "SW_fu",
        ["SW_base", "z_mbi_prob_icbt", "age", "sex", "education"],
        "z_mbi_prob_icbt",
    )

    for grp_name, key in [("Antidepressant", "T2_simple_antidep_AD_prob"), ("Control", "T2_simple_control_AD_prob")]:
        sub_g = wide[wide["treatment_group"] == grp_name].copy()
        sub_g["z_mbi_g"] = zscore(sub_g["mbi_prob"])
        tests[key] = ols_hc3(sub_g, "AD_fu", ["AD_base", "z_mbi_g", "age", "sex", "education"], "z_mbi_g")

    sub_tc = wide[wide["treatment_group"].isin(["iCBT", "Control"])].copy()
    sub_tc["is_iCBT"] = (sub_tc["treatment_group"] == "iCBT").astype(float)
    sub_tc["z_mbi_prob_sub"] = zscore(sub_tc["mbi_prob"])
    sub_tc["icbt_x_mbi_prob"] = sub_tc["is_iCBT"] * sub_tc["z_mbi_prob_sub"]
    tests["T3_pips_icbt_vs_control_AD_prob"] = ols_hc3(
        sub_tc,
        "AD_fu",
        ["AD_base", "is_iCBT", "z_mbi_prob_sub", "icbt_x_mbi_prob", "age", "sex", "education"],
        "icbt_x_mbi_prob",
    )

    icbt_m = wide.loc[wide["treatment_group"] == "iCBT", "mbi_prob"].dropna()
    ad_m = wide.loc[wide["treatment_group"] == "Antidepressant", "mbi_prob"].dropna()
    t_bal, p_bal = stats.ttest_ind(icbt_m, ad_m, equal_var=False)

    return {
        "cohort": "Donegan et al. (2025) PIPS Experiment 2 (OSF 6pztf, DOI 10.1038/s41398-025-03722-8)",
        "design": "Observational 4-week longitudinal multi-arm cohort (NOT randomized)",
        "n_participants_total": int(len(wide)),
        "n_excluded_missing_twostep_cell": int(wide["mbi_prob"].isna().sum()),
        "group_summary": grp_summary,
        "baseline_mbi_balance_icbt_vs_antidep": {
            "diff_mean": float(icbt_m.mean() - ad_m.mean()),
            "welch_t": float(t_bal),
            "p_value": float(p_bal),
        },
        "models": tests,
    }, wide


def analyze_wettstein(paths: dict[str, Path]) -> tuple[dict[str, Any], pd.DataFrame]:
    w = pd.read_csv(paths["wettstein_AAQoL_CBT_dataset_2026.csv"], decimal=",")
    num_cols = ["Lft", "Sekse", "CGT", "Minuten", "Totaalvoor", "LP", "PH", "LO", "R",
                "TotaalNa", "LPna", "PHna", "LOna", "Rna", "TotaalFU", "LPfu", "PHfu"]
    for c in num_cols:
        w[c] = pd.to_numeric(w[c], errors="coerce")

    w["is_CBT"] = (w["BehandType_name"] == "Combinatie Therapie").astype(float)
    w["missing_post"] = w["TotaalNa"].isna().astype(float)
    w["tot_change_post"] = w["TotaalNa"] - w["Totaalvoor"]
    w["ph_change_post"] = w["PHna"] - w["PH"]

    grp_summary = {}
    for g, sub in w.groupby("BehandType_name"):
        grp_summary[str(g)] = {
            "n_total": int(len(sub)),
            "n_baseline_aaqol": int(sub["Totaalvoor"].notna().sum()),
            "n_post_aaqol": int(sub["TotaalNa"].notna().sum()),
            "n_complete_pre_post": int(sub[["Totaalvoor", "TotaalNa"]].dropna().shape[0]),
            "n_fu_aaqol": int(sub[["Totaalvoor", "TotaalFU"]].dropna().shape[0]),
            "n_cgt_gt0": int((sub["CGT"] > 0).sum()),
            "n_cgt_gt0_complete_pre_post": int(((sub["CGT"] > 0) & sub["Totaalvoor"].notna() & sub["TotaalNa"].notna()).sum()),
            "cgt_sessions_mean": float(sub["CGT"].mean()),
            "cgt_sessions_sd": float(sub["CGT"].std(ddof=1)),
            "LP_base_mean": float(sub["LP"].mean()),
            "LP_base_sd": float(sub["LP"].std(ddof=1)),
            "PH_base_mean": float(sub["PH"].mean()),
            "Totaalvoor_mean": float(sub["Totaalvoor"].mean()),
            "TotaalNa_mean": float(sub["TotaalNa"].mean()),
            "tot_change_post_mean": float(sub["tot_change_post"].mean()),
        }

    tests: dict[str, Any] = {}

    # T5 (Primary interaction): Post-treatment Total AAQoL moderation by baseline Life Productivity (LP)
    sub_post = w.dropna(subset=["Totaalvoor", "TotaalNa", "LP", "Lft", "Sekse"]).copy()
    sub_post["z_LP"] = zscore(sub_post["LP"])
    sub_post["z_tot_base"] = zscore(sub_post["Totaalvoor"])
    sub_post["cbt_x_zLP"] = sub_post["is_CBT"] * sub_post["z_LP"]
    sub_post["cbt_x_zTot"] = sub_post["is_CBT"] * sub_post["z_tot_base"]

    tests["T5_wettstein_post_Total_x_LP"] = ols_hc3(
        sub_post,
        "TotaalNa",
        ["Totaalvoor", "is_CBT", "z_LP", "cbt_x_zLP", "Lft", "Sekse"],
        "cbt_x_zLP",
    )
    # Zero-session comparator sensitivity (exclude 16/278 Med-only complete cases with CGT > 0)
    sub_post_z0 = sub_post[(sub_post["is_CBT"] == 1.0) | (sub_post["CGT"] == 0)].copy()
    sub_post_z0["z_LP_z0"] = zscore(sub_post_z0["LP"])
    sub_post_z0["cbt_x_zLP_z0"] = sub_post_z0["is_CBT"] * sub_post_z0["z_LP_z0"]
    tests["T5z_wettstein_post_Total_x_LP_zero_cgt_ctrl"] = ols_hc3(
        sub_post_z0,
        "TotaalNa",
        ["Totaalvoor", "is_CBT", "z_LP_z0", "cbt_x_zLP_z0", "Lft", "Sekse"],
        "cbt_x_zLP_z0",
    )
    tests["T5s_wettstein_post_Total_x_TotBase"] = ols_hc3(
        sub_post,
        "TotaalNa",
        ["is_CBT", "z_tot_base", "cbt_x_zTot", "Lft", "Sekse"],
        "cbt_x_zTot",
    )
    tests["T5u_wettstein_post_Total_x_LP_unadj"] = ols_hc3(
        sub_post,
        "TotaalNa",
        ["Totaalvoor", "is_CBT", "z_LP", "cbt_x_zLP"],
        "cbt_x_zLP",
    )

    # T6 (Primary interaction): Post-treatment Psychological Health (PHna) moderation by baseline LP
    sub_ph = w.dropna(subset=["PH", "PHna", "LP", "Lft", "Sekse"]).copy()
    sub_ph["z_LP"] = zscore(sub_ph["LP"])
    sub_ph["cbt_x_zLP"] = sub_ph["is_CBT"] * sub_ph["z_LP"]
    tests["T6_wettstein_post_PH_x_LP"] = ols_hc3(
        sub_ph,
        "PHna",
        ["PH", "is_CBT", "z_LP", "cbt_x_zLP", "Lft", "Sekse"],
        "cbt_x_zLP",
    )
    sub_ph_z0 = sub_ph[(sub_ph["is_CBT"] == 1.0) | (sub_ph["CGT"] == 0)].copy()
    sub_ph_z0["z_LP_z0"] = zscore(sub_ph_z0["LP"])
    sub_ph_z0["cbt_x_zLP_z0"] = sub_ph_z0["is_CBT"] * sub_ph_z0["z_LP_z0"]
    tests["T6z_wettstein_post_PH_x_LP_zero_cgt_ctrl"] = ols_hc3(
        sub_ph_z0,
        "PHna",
        ["PH", "is_CBT", "z_LP_z0", "cbt_x_zLP_z0", "Lft", "Sekse"],
        "cbt_x_zLP_z0",
    )

    sub_lp = w.dropna(subset=["LP", "LPna", "Lft", "Sekse"]).copy()
    sub_lp["z_LP"] = zscore(sub_lp["LP"])
    sub_lp["cbt_x_zLP"] = sub_lp["is_CBT"] * sub_lp["z_LP"]
    tests["T7_wettstein_post_LP_x_LP"] = ols_hc3(
        sub_lp,
        "LPna",
        ["is_CBT", "z_LP", "cbt_x_zLP", "Lft", "Sekse"],
        "cbt_x_zLP",
    )

    sub_fu = w.dropna(subset=["Totaalvoor", "TotaalFU", "LP", "Lft", "Sekse"]).copy()
    sub_fu["z_LP"] = zscore(sub_fu["LP"])
    sub_fu["cbt_x_zLP"] = sub_fu["is_CBT"] * sub_fu["z_LP"]
    tests["T8_wettstein_fu_Total_x_LP"] = ols_hc3(
        sub_fu,
        "TotaalFU",
        ["Totaalvoor", "is_CBT", "z_LP", "cbt_x_zLP", "Lft", "Sekse"],
        "cbt_x_zLP",
    )

    sub_cbt = w[(w["is_CBT"] == 1.0) & w["LP"].notna()].copy()
    sub_cbt["z_LP"] = zscore(sub_cbt["LP"])
    tests["T9a_wettstein_cbt_sessions_by_LP"] = ols_hc3(
        sub_cbt,
        "CGT",
        ["z_LP", "Lft", "Sekse"],
        "z_LP",
    )
    tests["T9b_wettstein_cbt_post_missing_by_LP"] = ols_hc3(
        sub_cbt,
        "missing_post",
        ["z_LP", "Lft", "Sekse"],
        "z_LP",
    )

    for arm_val, key in [(1.0, "T5_simple_cbt_Total_by_LP"), (0.0, "T5_simple_med_Total_by_LP")]:
        sg = sub_post[sub_post["is_CBT"] == arm_val].copy()
        sg["z_LP_arm"] = zscore(sg["LP"])
        tests[key] = ols_hc3(sg, "TotaalNa", ["Totaalvoor", "z_LP_arm", "Lft", "Sekse"], "z_LP_arm")

    cbt_lp = w.loc[w["is_CBT"] == 1.0, "LP"].dropna()
    med_lp = w.loc[w["is_CBT"] == 0.0, "LP"].dropna()
    t_bal, p_bal = stats.ttest_ind(cbt_lp, med_lp, equal_var=False)

    return {
        "cohort": "Wettstein et al. (2026) Adult ADHD CBT+Med vs Med-only (OSF q4cnm, DOI 10.1371/journal.pone.0356825)",
        "design": "Observational clinical cohort (620 exported OSF records of 627 invited in parent paper; 159 total FU, 154 complete pre+FU; NOT randomized)",
        "n_participants_total": int(len(w)),
        "n_cbt_missing_post_among_baseline_LP": int(sub_cbt["missing_post"].sum()),
        "n_cbt_baseline_LP": int(len(sub_cbt)),
        "group_summary": grp_summary,
        "baseline_LP_balance_cbt_vs_med": {
            "diff_mean": float(cbt_lp.mean() - med_lp.mean()),
            "welch_t": float(t_bal),
            "p_value": float(p_bal),
        },
        "models": tests,
    }, w


def plot_binned_group(
    ax: plt.Axes,
    x: np.ndarray,
    y: np.ndarray,
    color: str,
    label: str,
    n_bins: int,
    x_grid: np.ndarray,
) -> None:
    """Plot aggregate quantile-binned means +/- SE (no individual participant coordinates) + OLS fit."""
    df_tmp = pd.DataFrame({"x": x, "y": y})
    df_tmp["bin"] = pd.qcut(df_tmp["x"], q=n_bins, duplicates="drop")
    agg = df_tmp.groupby("bin", observed=True).agg(
        x_mean=("x", "mean"),
        y_mean=("y", "mean"),
        y_se=("y", lambda s: s.std(ddof=1) / np.sqrt(len(s))),
        n=("y", "size"),
    )
    agg = agg[agg["n"] >= 8]
    ax.errorbar(
        agg["x_mean"],
        agg["y_mean"],
        yerr=agg["y_se"],
        fmt="o",
        color=color,
        markersize=4.2,
        elinewidth=1.0,
        capsize=2.0,
        alpha=0.85,
    )
    slope, intercept, _, _, _ = stats.linregress(x, y)
    y_hat = intercept + slope * x_grid
    n_g = len(x)
    s_err = np.sqrt(np.sum((y - (intercept + slope * x)) ** 2) / (n_g - 2))
    se_line = s_err * np.sqrt(1.0 / n_g + ((x_grid - x.mean()) ** 2) / np.sum((x - x.mean()) ** 2))
    t_c = stats.t.ppf(0.975, df=n_g - 2)
    ax.plot(x_grid, y_hat, color=color, lw=2.0, label=label)
    ax.fill_between(x_grid, y_hat - t_c * se_line, y_hat + t_c * se_line, color=color, alpha=0.14)


def plot_figure(pips_wide: pd.DataFrame, wett_df: pd.DataFrame, summary: dict[str, Any]) -> None:
    """Render aggregate-only binned-mean + OLS vector figure (zero individual coordinates)."""
    FIG_OUT.parent.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.3), dpi=300)

    # Panel A: PIPS (Donegan et al., 2025)
    ax = axes[0]
    p_valid = pips_wide.dropna(subset=["mbi_prob", "AD_change"]).copy()
    p_valid["z_mbi"] = zscore(p_valid["mbi_prob"])
    colors = {"iCBT": "#1f4e79", "Antidepressant": "#c0392b", "Control": "#7f8c8d"}
    bins_map = {"iCBT": 10, "Antidepressant": 5, "Control": 5}
    x_grid = np.linspace(-2.0, 2.0, 80)
    for grp in ["iCBT", "Antidepressant", "Control"]:
        sub = p_valid[p_valid["treatment_group"] == grp]
        plot_binned_group(
            ax,
            sub["z_mbi"].to_numpy(),
            sub["AD_change"].to_numpy(),
            colors[grp],
            f"{grp} (n={len(sub)})",
            bins_map[grp],
            x_grid,
        )

    t1 = summary["pips"]["models"]["T1_pips_icbt_vs_antidep_AD_prob"]
    t2 = summary["pips"]["models"]["T2_pips_within_icbt_AD_prob"]
    ax.axhline(0.0, color="#444444", lw=0.7, ls="--", alpha=0.6)
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-0.65, 1.05)
    ax.set_xlabel("Baseline Model-Based Planning (z-score, Two-Step Task)")
    ax.set_ylabel("4-Week Anxious-Depression Improvement (AD base - fu)")
    ax.set_title("A. PIPS Adult Cohort (Donegan et al., 2025; observational)", fontsize=9.3, fontweight="bold")
    ax.legend(frameon=False, loc="upper left", fontsize=8)
    ax.text(
        0.02, 0.04,
        f"ANCOVA on AD_fu (lower=better), iCBT x MBI (vs Antidep): B = {t1['estimate']:+.3f} (p = {t1['p_value']:.3f})\n"
        f"ANCOVA on AD_fu, within-iCBT (n={t2['n']}): B = {t2['estimate']:+.3f} (p = {t2['p_value']:.3f})",
        transform=ax.transAxes, fontsize=7.0,
        bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor="#cccccc", alpha=0.92),
    )

    # Panel B: Wettstein et al. (2026)
    ax = axes[1]
    w_valid = wett_df.dropna(subset=["LP", "Totaalvoor", "TotaalNa"]).copy()
    w_valid["z_LP"] = zscore(w_valid["LP"])
    w_colors = {1.0: "#1f4e79", 0.0: "#d35400"}
    w_labels = {
        1.0: f"Med + PE + CBT (n={int((w_valid['is_CBT']==1.0).sum())})",
        0.0: f"Med + PE Only (n={int((w_valid['is_CBT']==0.0).sum())})",
    }
    for arm in [1.0, 0.0]:
        sub = w_valid[w_valid["is_CBT"] == arm]
        plot_binned_group(
            ax,
            sub["z_LP"].to_numpy(),
            sub["tot_change_post"].to_numpy(),
            w_colors[arm],
            w_labels[arm],
            8,
            x_grid,
        )

    t5 = summary["wettstein"]["models"]["T5_wettstein_post_Total_x_LP"]
    t6 = summary["wettstein"]["models"]["T6_wettstein_post_PH_x_LP"]
    ax.axhline(0.0, color="#444444", lw=0.7, ls="--", alpha=0.6)
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-5.0, 52.0)
    ax.set_xlabel("Baseline AAQoL Life Productivity (z-score; lower = worse EF/org)")
    ax.set_ylabel("Post-Treatment Total AAQoL Gain (Post - Base)")
    ax.set_title("B. Adult ADHD Cohort (Wettstein et al., 2026; observational)", fontsize=9.3, fontweight="bold")
    ax.legend(frameon=False, loc="upper right", fontsize=8)
    ax.text(
        0.02, 0.04,
        f"CBT x LP (Total QoL ANCOVA, n={t5['n']}): B = {t5['estimate']:+.2f} (p = {t5['p_value']:.3f})\n"
        f"CBT x LP (Psych Health ANCOVA, n={t6['n']}): B = {t6['estimate']:+.2f} (p = {t6['p_value']:.3f})",
        transform=ax.transAxes, fontsize=7.0,
        bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor="#cccccc", alpha=0.92),
    )

    fig.tight_layout()
    fig.savefig(FIG_OUT, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    paths = ensure_cached_files()
    pips_res, pips_wide = analyze_pips(paths)
    wett_res, wett_df = analyze_wettstein(paths)

    primary_keys = [
        ("pips", "T1_pips_icbt_vs_antidep_AD_prob"),
        ("pips", "T2_pips_within_icbt_AD_prob"),
        ("wettstein", "T5_wettstein_post_Total_x_LP"),
        ("wettstein", "T6_wettstein_post_PH_x_LP"),
    ]
    raw_ps = [
        (pips_res if src == "pips" else wett_res)["models"][k]["p_value"]
        for src, k in primary_keys
    ]
    adj_ps = holm_bonferroni(raw_ps)
    primary_summary = {}
    for (src, k), p_raw, p_holm in zip(primary_keys, raw_ps, adj_ps):
        m = (pips_res if src == "pips" else wett_res)["models"][k]
        m["p_holm_primary4"] = p_holm
        primary_summary[k] = {
            "cohort": src,
            "n": m["n"],
            "outcome_sd": m["outcome_sd"],
            "estimate": m["estimate"],
            "se_hc3": m["se_hc3"],
            "ci95_hc3": m["ci95_hc3"],
            "ci95_boot": m["ci95_boot"],
            "partial_r": m["partial_r"],
            "r_equiv_hc3": m["r_equiv_hc3"],
            "mdes_80": m["mdes_80"],
            "mdes_80_outcome_sd": m["mdes_80_outcome_sd"],
            "p_value": p_raw,
            "p_holm_primary4": p_holm,
        }

    # Distinct participant records entering the 4 primary regressions: 694 (PIPS T1 covers T2's 611) + 558 (Wettstein T5 & T6) = 1,252
    summary = {
        "experiment": "07_open_ipd_ef_adhd_moderation_test_start_28Dec2026",
        "sources": SOURCES,
        "n_total_source_records": pips_res["n_participants_total"] + wett_res["n_participants_total"],
        "n_distinct_primary_regression_records": (
            pips_res["models"]["T1_pips_icbt_vs_antidep_AD_prob"]["n"]
            + wett_res["models"]["T5_wettstein_post_Total_x_LP"]["n"]
        ),
        "primary_family_holm4": primary_summary,
        "pips": pips_res,
        "wettstein": wett_res,
    }

    out_json = RESULTS_DIR / "ipd_moderation_summary.json"
    out_json.write_text(json.dumps(summary, indent=2) + "\n")

    out_csv = RESULTS_DIR / "ipd_moderation_table.csv"
    rows = []
    for cohort_name, res in [("pips_2025", pips_res), ("wettstein_2026", wett_res)]:
        for model_id, m in res["models"].items():
            rows.append({
                "cohort": cohort_name,
                "model_id": model_id,
                "n": m["n"],
                "target_term": m["target_term"],
                "estimate": f"{m['estimate']:.6f}",
                "se_hc3": f"{m['se_hc3']:.6f}",
                "ci95_low": f"{m['ci95_hc3'][0]:.6f}",
                "ci95_high": f"{m['ci95_hc3'][1]:.6f}",
                "boot95_low": f"{m['ci95_boot'][0]:.6f}",
                "boot95_high": f"{m['ci95_boot'][1]:.6f}",
                "partial_r": f"{m['partial_r']:.6f}",
                "r_equiv_hc3": f"{m['r_equiv_hc3']:.6f}",
                "mdes_80": f"{m['mdes_80']:.6f}",
                "mdes_80_outcome_sd": f"{m['mdes_80_outcome_sd']:.6f}",
                "p_value": f"{m['p_value']:.6g}",
                "p_holm_primary4": f"{m['p_holm_primary4']:.6g}" if "p_holm_primary4" in m else "",
            })
    with out_csv.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    plot_figure(pips_wide, wett_df, summary)

    print("=== EXPERIMENT 07 SUMMARY (POST DUAL-QA FIXES) ===")
    print(json.dumps(primary_summary, indent=2))
    print("\nT5z (zero-CGT comparator):", wett_res["models"]["T5z_wettstein_post_Total_x_LP_zero_cgt_ctrl"]["n"],
          round(wett_res["models"]["T5z_wettstein_post_Total_x_LP_zero_cgt_ctrl"]["estimate"], 4),
          "p=", round(wett_res["models"]["T5z_wettstein_post_Total_x_LP_zero_cgt_ctrl"]["p_value"], 4))
    print("T6z (zero-CGT comparator):", wett_res["models"]["T6z_wettstein_post_PH_x_LP_zero_cgt_ctrl"]["n"],
          round(wett_res["models"]["T6z_wettstein_post_PH_x_LP_zero_cgt_ctrl"]["estimate"], 4),
          "p=", round(wett_res["models"]["T6z_wettstein_post_PH_x_LP_zero_cgt_ctrl"]["p_value"], 4))


if __name__ == "__main__":
    main()
