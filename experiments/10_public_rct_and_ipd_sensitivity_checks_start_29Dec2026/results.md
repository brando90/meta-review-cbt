# Experiment 10 Live Results — Public-Dataset RCT & IPD Sensitivity Checks (12-29-2026)

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026/results.md>
**Companion Google Doc:** <https://docs.google.com/document/d/1hAh87FjF-ZFVRwlvQUYx4bcy2Qj8Sc4Zn0KptOFiS6c/edit>

**Status:** COMPLETE (verified `12-29-2026 19:35 CST`)
**Last updated:** `12-29-2026 19:35 CST`

| Phase | Scope | Status | Summary |
|---|---|---|---|
| Phase 1 | Pre-registration lock (`PREREG.md`) | `DONE` | Locked at commit `2f77c53` on `origin/main` before script execution (with Amendment 01 documenting Donegan et al.'s `max(n_valid)=149` transition count). |
| Phase 2 | Arm 10A Observational IPD Sensitivity & TOST (`Donegan 2025`, `Wettstein 2026`) | `DONE` | `4/4` models equivalent within `abs(partial r) < 0.20` (`p_TOST_Holm <= 1.04e-4`); `1/4` (`T1`) within `< 0.10` (`p_Holm = 0.048`); `T2` rules out `>= 0.10` outcome-SD slope (`min_equiv90 = 0.086` SD) while `T1/T5/T6` have `0.171–0.215` SD bounds; overlap weighting cuts `max abs(SMD)` from `0.206–0.448` to `<= 7.0e-7` (`3/3` null, `p_Holm = 1.000`); `4/4` bottom-quartile (`<= P25`) tail tests null (`p_Holm = 1.000`). |
| Phase 3 | Arm 10B Open RCT Meta-Analytic Sensitivity (`6` ODC-By-1.0 Metapsy MARDs) | `DONE` | `H10B-1` (`k=135` Anxiety CBT WL inflation `+0.360 [+0.141, +0.580], p_Holm=0.0044`), `H10B-2` (`k=259` Depression CBT WL inflation `+0.353 [+0.171, +0.534], p_Holm=0.00064`), & `H10B-3` (`k=394` Low-RoB attenuation `-0.212 [-0.360, -0.064], p_Holm=0.0104`; WL-adjusted `-0.165, p=0.0256`) CONFIRMED; `H10B-4` Low-RoB CBT vs. BAT contrast inconclusive (`k=120`, `+0.077 [-0.216, +0.370], p_Holm=0.604`); `k=271` unique CBT response trials (`275` pairs across `7` disorders in the `8`-disorder database; `4,819/12,271` vs. `1,614/9,846`) response rate `40.0% [36.9%, 43.2%]` vs. `14.5%` control (`40.3%` vs. `17.8%` in `k=52` Low-RoB trials). |
| Phase 4 | Unit tests (`5/5`) & vector Figure 4 | `DONE` | `5/5` unit tests PASS; `latex/figures/fig4_public_sensitivity_tost_and_metapsy.pdf` rendered with `0` individual participant coordinates. |

**TLDR-end:** [meta-review-cbt: Exp 10 public-dataset sensitivity checks] Completed pre-registered Arm 10A TOST/overlap-weight/tail checks (`N=1,401` / `n=1,252`, Two-Step QC `705/781` & stay-rate `747/781`) and Arm 10B open Metapsy RCT sensitivity suite (`6` Zenodo MARDs, `394` unique Anxiety+Depression CBT RCTs + `271` unique CBT response RCTs across `7` disorders; `5/5` tests PASS, `$0.00` spend).

As of 12-30-2026, the stored low-risk anxiety subgroup without waitlists contains three trials, g = 0.288 (95% interval −0.458 to 1.033). The indirect comparison with activation did not test equivalence. These clarifications use the original [analysis output](results/public_sensitivity_summary.json).
