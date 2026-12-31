# Experiment 10: Pre-Registered Public-Dataset Sensitivity & Equivalence Checks (12-29-2026)

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026/README.md>

**TLDR:** Executes pre-registered (`PREREG.md` locked at [`2f77c53`](https://github.com/brando90/meta-review-cbt/commit/2f77c53fac8142e7f74b39985be2243f3d21494f) per Scientific Rigor 12; `$0.00` spend, `0` LLM calls) formal Two One-Sided Tests (TOST) equivalence, propensity-score overlap weighting, and bottom-quartile nonlinearity checks across two open observational adult Individual Participant Data (IPD) cohorts (`Donegan et al., 2025` `N = 781`; `Wettstein et al., 2026` `N = 620`), alongside a study-unique Restricted Maximum Likelihood + Hartung–Knapp–Sidik–Jonkman (REML+HKSJ) randomized controlled trial (RCT) meta-analytic sensitivity suite across six SHA-256-verified Open Data Commons Attribution (ODC-By-1.0) Metapsy databases (`394` unique Anxiety + Depression CBT RCTs, `29` unique Transdiagnostic CBT RCTs, and `271` unique CBT Response-Rate RCTs [`275` study-by-disorder pairs] across `7` psychiatric disorders in the `8`-disorder response database).

---

## Key Verified Results

### Arm 10A — Observational IPD Equivalence (TOST), Overlap Weighting & Tail Checks

1. **Formal TOST Equivalence Bounds (`A1`, Holm `m = 4`):**
   - On FWL-residualized partial Pearson $r$, **all `4/4` models establish statistical equivalence within $|\text{partial } r| < 0.20$** after Holm correction ($p_{\text{TOST, Holm}} \le 1.04 \times 10^{-4}$).
   - At the strict small margin $|\text{partial } r| < 0.10$, only `T1` (`r = +0.014`, 90% CI `[-0.049, +0.077]`, $p_{\text{TOST, Holm}} = 0.048$) meets $\alpha = 0.05$, while `T5` (`r = +0.019 [-0.051, +0.089]`, $p_{\text{Holm}} = 0.059$), `T6` (`r = -0.013 [-0.083, +0.058]`, $p_{\text{Holm}} = 0.059$), and `T2` (`r = +0.052 [-0.015, +0.118]`, $p_{\text{Holm}} = 0.116$) remain inconclusive.
   - On standardized outcome-SD regression units ($\beta_{\text{std}} = B / \text{SD}(Y)$), within-iCBT `T2` (`n = 611`) rules out slopes $\ge 0.10$ outcome SDs (`90% HC3 CI [-0.009, +0.086]` SD; minimum 90% equivalence margin `0.086` SD), whereas the three between-arm observational interactions (`T1`, `T5`, `T6`) have minimum 90% equivalence margins of `0.171–0.215` outcome SDs—quantifying why existing observational cohorts rule out moderate moderation without ruling out small between-arm interactions.
2. **Propensity-Score Overlap Weighting (`A2`, Li, Morgan, & Zaslavsky, 2018; Holm `m = 3`):**
   - Reduces maximum baseline covariate imbalance (`max |SMD|`) from `0.448 -> 7.0e-7` (`T1`), `0.272 -> 2.4e-7` (`T5`), and `0.206 -> 1.1e-7` (`T6`), completely eliminating Wettstein et al.'s baseline Life Productivity difference while leaving all `3/3` interactions null (`T1` $B = +0.050, p_{\text{Holm}} = 1.000$; `T5` $B = +0.44, p_{\text{Holm}} = 1.000$; `T6` $B = -0.04, p_{\text{Holm}} = 1.000$).
3. **Bottom-Quartile (`<= P25`) Clinical-Impairment Tail (`A3`) & Quality/Dose Checks (`A4`):**
   - All `4/4` bottom-quartile impairment models (`p_Holm = 1.000`), quadratic curvature terms, Two-Step quality-filtered PIPS models (`705 / 781` participants with $\ge 135/149$ valid transitions and $0.05 < \text{stay rate} < 0.95$; `747 / 781` on stay-rate bounds alone), and continuous CBT session-count interactions (`z(CGT) × z(LP)`) are nonsignificant.

### Arm 10B — Open Metapsy RCT Trial-Level Meta-Analytic Sensitivity Suite (`6` ODC-By-1.0 Databases)

| Pre-Registered Hypothesis / Stratum | Unique Studies (`k`) | Estimate [95% HKSJ CI] | $I^2$ / Raw $p$ | Holm $p$ (`m=4`) | Verdict |
|---|---:|---:|---:|---:|---|
| **`H10B-1`:** Anxiety CBT (`GAD+Panic+SAD`) Waitlist vs. Non-Waitlist (`Delta g`) | `135` (`97` WL, `38` non-WL) | **`+0.360 [+0.141, +0.580]`** | `p = 0.00148` | **`0.00444`** | **CONFIRMED** (`g = 0.993` WL vs. `0.616` CAU/Placebo; `0.288 [-0.458, +1.033]` in `k=3` Low-RoB Non-WL) |
| **`H10B-2`:** Depression CBT Waitlist vs. Non-Waitlist (`Delta g`) | `259` (`108` WL, `151` non-WL) | **`+0.353 [+0.171, +0.534]`** | `p = 0.000160` | **`0.000640`** | **CONFIRMED** (`g = 0.994` WL vs. `0.649` non-WL; `0.587 [0.415, 0.759]` in `k=66` Low-RoB Non-WL) |
| **`H10B-3`:** Low-RoB vs. Non-Low-RoB Attenuation (`Anxiety + Depression` CBT, `Delta g`) | `394` (`119` Low, `275` Non-Low) | **`-0.212 [-0.360, -0.064]`** | `p = 0.00522` | **`0.0104`** | **CONFIRMED** (Waitlist-adjusted `Delta g = -0.165 [-0.309, -0.020], p = 0.0256`) |
| **`H10B-4`:** Low-RoB Depression CBT vs. Behavioral Activation (`Delta g`, adj. WL) | `120` (`101` CBT, `19` BAT; `2` shared excl.) | **`+0.077 [-0.216, +0.370]`** | `p = 0.604` | **`0.604`** | **INCONCLUSIVE INDIRECT CONTRAST** (Low-RoB `g = 0.667` CBT vs. `0.574` BAT) |
| **Secondary:** 7-of-8-Disorder Trial-Level CBT Absolute Response Rate (`data-total-response`) | `271` (`275` pairs; `52` Low-RoB) | **`40.0% [36.9%, 43.2%]`** (`4,819/12,271`) | `I^2 = 80.9%` | — | Control `14.5% [13.0%, 16.1%]` (`1,614/9,846`); Low-RoB CBT `40.3% [34.0%, 47.1%]` vs. `17.8%` ctrl (`~60.0%` non-response) |

## Reproducibility

```bash
python3 experiments/10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026/scripts/run_public_sensitivity_checks.py
python3 -m unittest experiments/10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026/tests/test_public_sensitivity_checks.py -v
```

As of 12-30-2026, the stored low-risk anxiety subgroup without waitlists contains three trials, g = 0.288 (95% interval −0.458 to 1.033). The indirect comparison with activation did not test equivalence. These clarifications use the original [analysis output](results/public_sensitivity_summary.json).

The 12-30-2026 figure revision stacks the panels and extends the horizontal axis to show the entire three-study interval. Rebuild from the saved estimates without fitting models by running `python3 experiments/10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026/scripts/run_public_sensitivity_checks.py --figure-only`.
