# Pre-Registration: Public-Dataset Sensitivity & Equivalence Checks (Experiment 10, 12-29-2026)

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026/PREREG.md>

**TLDR:** Pre-specifies and locks all statistical models, equivalence bounds, propensity-score overlap weights, study-level aggregation rules, and Holm–Bonferroni multiple-comparison families (`results_exist_at_freeze: false` for Arm 10B Metapsy RCTs; secondary sensitivity extension for Arm 10A OSF IPD) prior to running `scripts/run_public_sensitivity_checks.py`, complying with Scientific Rigor 12 (`$0.00` API spend, `0` LLM calls).

- **Date locked:** `12-29-2026`
- **Experiment folder:** `experiments/10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026/`
- **Compute / Model / API spend:** Pure deterministic CPU statistics (`numpy`, `scipy`, `pandas`); `0` LLM calls; `$0.00` spend.
- **Target manuscript:** *Why Does CBT Fail? A Critical Review of Ten Proposed Explanations, with Executive Function and Adult ADHD as a Test Case* (*Clinical Psychology Review* / *Perspectives on Psychological Science*).

---

## 1. Data Provenance & Prior-Inspection Disclosure

1. **Arm 10A — Observational Adult Individual Participant Data (IPD) Cohorts (`2` OSF datasets, previously analyzed for primary linear OLS null tests in `experiments/07_open_ipd_ef_adhd_moderation_test_start_28Dec2026/` on `12-28-2026`):**
   - **Donegan et al. (2025)**, *Translational Psychiatry*, DOI `10.1038/s41398-025-03722-8`, OSF `https://osf.io/6pztf/` (`N = 781`: `611` guided internet CBT [iCBT], `83` antidepressant, `87` control; SHA-256 pinned in Experiment 07).
   - **Wettstein et al. (2026)**, *PLOS ONE*, DOI `10.1371/journal.pone.0356825`, OSF `https://doi.org/10.17605/OSF.IO/Q4CNM` (`N = 620` exported adult ADHD records: `297` pharmacotherapy + psychoeducation + add-on CBT vs. `323` pharmacotherapy + psychoeducation; SHA-256 pinned in Experiment 07).
   - *Transparency status:* Secondary sensitivity and formal equivalence (TOST) extension designed specifically to test Wave-1 QA critiques (lack of formal equivalence bounds, observational baseline imbalance, potential bottom-quartile threshold nonlinearity, and task-engagement filtering).

2. **Arm 10B — Open Randomized Controlled Trial (RCT) Trial-Level Meta-Analytic Databases (`6` peer-reviewed ODC-By-1.0 Metapsy MARD releases on GitHub/Zenodo; `results_exist_at_freeze: false` — never previously analyzed in this repository):**
   - **`data-gad-psyctr`** (Generalized Anxiety Disorder RCTs; Zenodo DOI `10.5281/zenodo.10185216`, ODC-By 1.0).
   - **`data-panic-psyctr`** (Panic Disorder RCTs; Zenodo DOI `10.5281/zenodo.7863722`, ODC-By 1.0).
   - **`data-sad-psyctr`** (Social Anxiety Disorder RCTs; Zenodo DOI `10.5281/zenodo.12726122`, ODC-By 1.0).
   - **`data-depression-psyctr`** (Adult Depression Psychotherapy RCTs; Zenodo DOI `10.5281/zenodo.7254845`, ODC-By 1.0).
   - **`data-depression-anxiety-transdiagnostic`** (Transdiagnostic Depression & Anxiety RCTs; Zenodo DOI `10.5281/zenodo.7243836`, ODC-By 1.0).
   - **`data-total-response`** (8-Disorder Trial-Level Psychotherapy Response Rates; Zenodo DOI `10.5281/zenodo.8408317`, ODC-By 1.0).

---

## 2. Locked Statistical Specifications & Decision Rules

### Arm 10A: Observational IPD Equivalence & Sensitivity Suite

- **A1. Two One-Sided Tests (TOST) Equivalence Analysis (`m = 4` primary regressions `T1, T2, T5, T6` from Exp 07):**
  - **Target metrics:**
    1. FWL-residualized partial Pearson correlation $r_{\text{part}}$ between the target moderator/interaction term and outcome after partialling out baseline severity and covariates, tested via Fisher-$z$ transformation $z = \operatorname{arctanh}(r_{\text{part}})$ with $\text{SE}_z = 1/\sqrt{n - p_{\text{cov}} - 3}$ (where $p_{\text{cov}}$ is the number of non-intercept covariates partialled out), cross-checked with 5,000-draw participant bootstrap 90% percentile confidence intervals (seed `20261229`).
    2. Standardized regression coefficient $\beta_{\text{std}} = \hat{B} / \text{SD}(Y)$ (change in outcome SD units per 1-SD change in baseline EF proxy, or difference in slopes between arms in outcome SD units per 1-SD EF proxy) with HC3 robust standard error $\text{SE}_{\text{std}} = \text{SE}_{\text{HC3}}(\hat{B}) / \text{SD}(Y)$ and Student-$t$ quantiles ($\text{df} = n - k$).
  - **Pre-declared equivalence margins:**
    - **Small margin:** $\Delta_{0.10} = 0.10$ (`|r_part| < 0.10`, `|beta_std| < 0.10` SD).
    - **Small-to-moderate margin:** $\Delta_{0.20} = 0.20$ (`|r_part| < 0.20`, `|beta_std| < 0.20` SD).
  - **Decision criterion:** Equivalence within $(-\Delta, +\Delta)$ is established iff Holm–Bonferroni-adjusted $p_{\text{TOST}}(\Delta) < 0.05$ across `m = 4` tests (`T1, T2, T5, T6`). Also report the exact minimum detectable equivalence bound $\Delta_{\min, 90\%} = |\hat{\theta}| + t_{0.95, \text{df}} \cdot \text{SE}$.

- **A2. Propensity-Score Overlap Weighting for Observational Confounding (`m = 3` between-arm interactions `T1, T5, T6`):**
  - Fit L2-penalized ($\lambda = 10^{-4}$ for numerical stability) logistic propensity model $e(X_i) = P(A_i = 1 \mid X_i)$ where $X_i$ includes baseline outcome, standardized baseline EF proxy (`z_MBI` or `z_LP`), age, sex (plus education in PIPS).
  - Compute exact overlap weights (Li, Morgan, & Zaslavsky, 2018, *JASA*): $w_i \propto 1 - \hat{e}(X_i)$ for $A_i = 1$ and $w_i \propto \hat{e}(X_i)$ for $A_i = 0$, normalized so $\sum_{A_i=1} w_i = \sum_{A_i=0} w_i$. Verify pre- vs. post-weighting standardized mean differences (SMDs) on every baseline covariate.
  - Estimate weighted least squares (WLS) ANCOVA with sandwich HC1/HC3-style robust variance on `T1, T5, T6` (Holm–Bonferroni `m = 3`).

- **A3. Clinical Impairment Tail (`Bottom-Quartile <= P25`) & Quadratic Nonlinearity Check (`m = 4`):**
  - Define binary severe baseline deficit $D_i = \mathbb{I}(\text{EF}_i \le Q_{0.25})$ within each analytic sample (`MBI_prob <= P25` in PIPS; `LP <= P25` in Wettstein).
  - Test $A_i \times D_i$ in `T1, T5, T6` and $D_i$ in within-iCBT `T2` via HC3 OLS adjusting for baseline outcome and demographics (Holm–Bonferroni `m = 4`). Report exploratory quadratic `z_EF^2` interaction $p$-values alongside.

- **A4. Task-Engagement & Continuous Session-Dose Sensitivity (descriptive robustness checks):**
  - PIPS quality-filtered subset: exclude participants with `< 150` valid baseline Two-Step trials or degenerate stay rates (`stay_rate <= 0.05` or `stay_rate >= 0.95`), re-estimating `T1` and `T2`. *(Amendment 01 technical note, 12-29-2026: Donegan et al.'s 150-trial Two-Step Task yields at most `149` `stay` transitions [`max(n_valid) = 149`, median `148`], so `< 150` transitions excluded `781/781` rows; the descriptive filter therefore evaluates `n_valid >= 135` [`>= 90%` valid transitions] with `0.05 < stay_rate < 0.95`, plus `0.05 < stay_rate < 0.95` alone.)*
  - Wettstein continuous session-dose moderation: test `z(CGT_sessions) x z(LP_base)` on post-treatment `Total AAQoL` and `Psychological Health` across complete pre–post cases (`n = 558`).

---

### Arm 10B: Open RCT Trial-Level Meta-Analytic Sensitivity Suite (`Metapsy` MARDs)

- **Effect-size & within-study dependency rule:**
  - Filter to post-treatment (`time == post`) randomized comparisons with valid sample sizes ($n_1 \ge 5, n_2 \ge 5$).
  - Use database-provided precomputed Hedges' `.g` and `.g_se` where present (verifying positive sign = lower symptoms / favorable to active psychotherapy arm); where `.g` is absent (`GAD`, `Panic`, `SAD` raw post-test means/SDs on symptom severity scales where lower = less severe), compute exact small-sample bias-corrected Hedges' $g$:
    $$d = \frac{\bar{X}_{\text{ctrl}} - \bar{X}_{\text{tx}}}{S_{\text{pooled}}}, \quad J(\text{df}) = 1 - \frac{3}{4(n_1 + n_2 - 2) - 1}, \quad g = J \cdot d, \quad v_g = J^2 \left(\frac{n_1 + n_2}{n_1 n_2} + \frac{d^2}{2(n_1 + n_2)}\right)$$
    dropping rows without valid continuous post-test means/SDs (`n >= 5` per arm) or precomputed `.g`/`.g_se`.
  - **Strict study-level independence:** Whenever a trial contributes $m > 1$ outcome instruments or sub-arms within the same `(study, analysis_stratum)`, aggregate them first to a single study-level point estimate $\bar{g}$ and correlated variance assuming conservative within-study outcome correlation $\rho = 0.50$:
    $$\bar{g} = \frac{\sum_{j=1}^m w_j g_j}{\sum_{j=1}^m w_j}, \quad v_{\text{agg}} = \frac{\sum_{j=1}^m v_j + \sum_{j \ne \ell} \rho \sqrt{v_j v_\ell}}{m^2} \text{ (or inverse-variance correlated formula)}$$
    using simple average $\bar{g} = \frac{1}{m}\sum_j g_j$ with exact correlated variance $v_{\text{agg}} = \frac{1}{m^2}\left(\sum_j v_j + \rho \sum_{j \ne \ell} \sqrt{v_j v_\ell}\right)$ (Borenstein et al., 2009, Ch. 24), so every study appears **at most once** per meta-analytic model.
- **Random-effects pooling & moderator contrast:**
  - Restricted Maximum Likelihood (REML) between-study variance $\hat{\tau}^2$ (with DerSimonian–Laird cross-check), **Hartung–Knapp–Sidik–Jonkman (HKSJ)** 95% confidence interval, $I^2$, and 95% prediction interval ($\hat{\mu} \pm t_{0.975, k-2}\sqrt{\hat{\tau}^2 + \text{SE}_{\text{HKSJ}}^2}$ for $k \ge 3$).
  - Between-subgroup moderator tests (`Waitlist` vs. `Care-as-Usual / Placebo`; `Low RoB` vs. `Non-Low RoB`; `CBT` vs. `Behavioral Activation`): random-effects meta-regression $y_i = \beta_0 + \beta_1 X_i + u_i + \epsilon_i$ ($u_i \sim \mathcal{N}(0, \tau_{\text{res}}^2)$ via REML) with Knapp–Hartung $t$-test on $\beta_1$.
- **Confirmatory Holm–Bonferroni Family (`m = 4` primary RCT sensitivity hypotheses at $\alpha = 0.05$):**
  1. **`H10B-1` (Adult Anxiety CBT Waitlist Inflation):** Across study-unique adult Anxiety (`GAD + Panic + SAD`) CBT vs. control RCTs, Waitlist comparisons (`wlc`) yield significantly larger Hedges' $g$ than Non-Waitlist (`cau` / `pill or psych placebo` / `other control`) comparisons ($\beta_{\text{WL}} > 0$).
  2. **`H10B-2` (Adult Depression CBT Waitlist Inflation):** In `data-depression-psyctr` CBT vs. control RCTs, Waitlist comparisons (`wlc`) yield significantly larger Hedges' $g$ than Non-Waitlist (`cau` / `other ctr`) comparisons ($\beta_{\text{WL}} > 0$).
  3. **`H10B-3` (Risk-of-Bias Attenuation in CBT RCTs):** Across combined unique adult Anxiety + Depression CBT vs. control RCTs, Low-Risk-of-Bias trials (strict low risk across all 4 Cochrane RoB 1 criteria [`rob == 4`] in depression/transdiagnostic databases and 5-domain Cochrane RoB 2 overall `Low` risk in anxiety databases; cross-disorder studies required to be `Low` across all included disorder evaluations) yield significantly smaller Hedges' $g$ than Non-Low-Risk-of-Bias trials ($\beta_{\text{LowRoB}} < 0$).
  4. **`H10B-4` (CBT vs. Behavioral Activation Parity in Low-RoB Depression RCTs):** In `data-depression-psyctr` Low-RoB trials against control conditions (adjusting for waitlist indicator), CBT (`cbt`) does not significantly outperform Behavioral Activation (`bat`) ($|\beta_{\text{CBT}-\text{BAT}}|$ nonsignificant, with 95% HKSJ CI reported).
- **Pre-declared secondary descriptive summaries:**
  - Small-study Egger regression intercept & PET slope-adjusted estimate within Anxiety and Depression CBT RCTs.
  - Trial-level absolute response rates (`improved.ig / n.ig` vs. `improved.cg / n.cg`) in `Cognitive Behavior Therapy` RCTs across disorders (all trials vs. Low-RoB trials) in `data-total-response` via random-effects logit-proportion pooling.

---

## 3. Ready-to-Paste Anonymous OSF / AsPredicted Pre-Registration Draft

> **Title:** Secondary Equivalence (TOST), Confounding, and Open-RCT Meta-Analytic Sensitivity Checks for a Critical Review of Cognitive Behavioral Therapy Failure Modes
> **1. Data status:** Existing open-access datasets only (`0` newly recruited human subjects). Observational IPD cohorts (`OSF 6pztf`, `OSF q4cnm`) were previously analyzed for 4 primary linear ANCOVA null checks; all formal TOST equivalence margins, overlap-weighted regressions, and tail-quartile models are locked here prior to execution. The six open ODC-By-1.0 Metapsy randomized controlled trial databases (`Zenodo 10185216, 7863722, 12726122, 7254845, 7243836, 8408317`) have not previously been analyzed in this project.
> **2. Hypotheses:** (Arm A) Test formal statistical equivalence at $|\text{partial } r| < 0.10$ and $< 0.20$ across 4 adult EF/ADHD CBT moderation models, propensity-score overlap-weighted interactions, and bottom-quartile ($\le P_{25}$) impairment interactions. (Arm B) Test 4 Holm-corrected random-effects meta-regression contrasts across open adult Anxiety and Depression CBT RCTs: waitlist inflation in anxiety (`H10B-1`) and depression (`H10B-2`), Cochrane Low-RoB attenuation (`H10B-3`), and Low-RoB CBT vs. Behavioral Activation parity adjusting for waitlist controls (`H10B-4`).
> **3. Dependent variables & aggregation:** Post-treatment symptom Hedges' $g$ (aggregated to 1 estimate per study per stratum assuming $\rho = 0.50$ within-study correlation) and trial response rates; 4-week Anxious-Depression (`PIPS`) and post-treatment AAQoL (`Wettstein`).
> **4. Analyses:** REML + Hartung–Knapp–Sidik–Jonkman random-effects meta-analysis and meta-regression; Fisher-$z$ / HC3 TOST equivalence tests; Li–Morgan–Zaslavsky overlap-weighted WLS; Holm–Bonferroni step-down correction within each declared family ($\alpha = 0.05$).
> **5. Outliers & exclusions:** Pre-specified Two-Step quality sensitivity (`>= 150` valid trials and $0.05 < \text{stay rate} < 0.95$); RCT arms require $n \ge 5$ per group at post-test.

---

## 4. Accurate Scientific Rigor 12 / Submission Form Disclosure

- **Target journal note:** This manuscript targets *Clinical Psychology Review* (primary) and *Perspectives on Psychological Science* (conceptual fallback), not ICML 2027. If summarized in cross-project reporting or adapted to any venue asking the p-hacking / pre-registration question:
  - **Accurate form answer:** *"All empirical analyses in this critical review are reproducible secondary analyses of existing peer-reviewed open-access datasets (`$0.00` data collection, `0` LLM judge scores). Experiment 07's initial 4-model observational IPD reanalysis was conducted prior to repository pre-registration (`12-28-2026`, Holm-corrected). Experiment 10's formal TOST equivalence bounds, propensity-score overlap weighting, tail-quartile nonlinearity checks, and all trial-level randomized controlled trial (RCT) meta-analytic sensitivity tests on six unseen ODC-By-1.0 Metapsy databases were pre-specified and committed in `PREREG.md` before executing the analysis scripts (`12-29-2026`), with exact Holm–Bonferroni familywise error control and zero post-hoc hypothesis promotion."*
