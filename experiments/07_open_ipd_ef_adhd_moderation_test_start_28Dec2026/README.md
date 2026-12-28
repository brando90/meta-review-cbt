# Experiment 07: Open-Data Individual Participant Data (IPD) Secondary Moderation Analyses (12-28-2026)

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/07_open_ipd_ef_adhd_moderation_test_start_28Dec2026/README.md>

**TLDR:** Reanalyzes two peer-reviewed, open-access observational adult clinical cohorts (`N = 1,401` total exported records; `n = 1,252` distinct participant records across the four primary models): (1) Donegan et al. (2025, *Translational Psychiatry*, `10.1038/s41398-025-03722-8`, OSF `6pztf`; `N = 781`: `611` iCBT, `83` Antidepressant, `87` Control; baseline Two-Step Task model-based planning × 4-week Anxious-Depression) and (2) Wettstein et al. (2026, *PLOS ONE*, `10.1371/journal.pone.0356825`, OSF `q4cnm`; `N = 620` exported records of `627` invited adults with ADHD: `297` Med+PE+CBT vs. `323` Med+PE only; `159` total 4–8y FU, `154` complete pre+FU). **Across both observational cohorts, all four primary tests (three treatment-by-proxy interactions and one within-iCBT prognostic slope) were nonsignificant after Holm correction (`p_Holm = 0.744–1.000`, residualized `abs(partial r) <= 0.052`).** These observational analyses corroborate and extend Donegan et al.'s (2025) primary null moderation test, do not establish statistical equivalence, and do not directly test the randomized component-specific predictions P1 and P4.

## Provenance & Privacy Safeguards

- Raw OSF CSV files are downloaded into gitignored `_build/exp07_cache/` and verified against pinned SHA-256 digests inside `scripts/run_ipd_moderation.py`.
- **Zero individual participant rows or individual scatter coordinates** are committed: tracked outputs contain only aggregate model summaries (`results/ipd_moderation_summary.json`, `results/ipd_moderation_table.csv`) and an aggregate quantile-binned-mean figure (`latex/figures/fig3_ipd_moderation.pdf`, minimum `n >= 8` per bin).

## Primary Family (Holm-Bonferroni across 4 tests; 3 interactions + 1 within-arm prognostic slope)

| Test ID | Cohort & Design (Observational) | Sample (`n`) | Target Term (Approx. HC3 OLS ANCOVA, adj. baseline + demographics) | Estimate [95% HC3 CI] | Bootstrap 95% CI (5,000 draws) | Residualized Partial $r$ | Nominal 80% MDES (raw / outcome SD) | Raw $p$ | Holm $p$ |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| **T1** (interaction) | PIPS (Donegan 2025): iCBT vs. Antidepressant (`AD_fu`) | `694` | `is_iCBT × z(MBI_prob)` | `+0.031 [-0.149, +0.211]` | `[-0.144, +0.221]` | `+0.014` | `0.257` / `0.305` SD | `0.736` | `1.000` |
| **T2** (prognostic) | PIPS (Donegan 2025): Within iCBT (`AD_fu`) | `611` | `z(MBI_prob)` | `+0.032 [-0.015, +0.079]` | `[-0.017, +0.076]` | `+0.052` | `0.067` / `0.081` SD | `0.186` | `0.744` |
| **T5** (interaction) | Wettstein (2026) Adult ADHD: Med+PE+CBT vs. Med+PE (`Total AAQoL`) | `558` | `is_CBT × z(LP_base)` | `+0.469 [-2.165, +3.104]` | `[-2.092, +3.060]` | `+0.019` | `3.764` / `0.293` SD | `0.727` | `1.000` |
| **T6** (interaction) | Wettstein (2026) Adult ADHD: Med+PE+CBT vs. Med+PE (`Psych Health`) | `558` | `is_CBT × z(LP_base)` | `-0.388 [-3.288, +2.512]` | `[-3.157, +2.372]` | `-0.013` | `4.143` / `0.251` SD | `0.793` | `1.000` |

*Direction keys:* In PIPS, lower `AD_fu` = fewer anxious-depression symptoms, so strong P1 predicts negative `is_iCBT × z(MBI_prob)` and negative within-iCBT `z(MBI_prob)`. In Wettstein (2026), higher `AAQoL` = better functioning and lower baseline `LP` = worse executive/organizational productivity impairment, so strong R1/P4 predicts positive `is_CBT × z(LP_base)`. `partial_r` is true FWL-residualized ordinary partial Pearson $r$ (HC3-$t$ equivalent `r_equiv_hc3` is also logged separately in JSON/CSV).

## Sensitivity & Exploratory Checks

- **L2-logistic MBI parameterization (`T1s`, `T2s`):** `iCBT × z(MBI_logit)` vs. Antidepressant remains nonsignificant (`+0.034 [-0.139, +0.208], p = 0.696`). Exploratory uncorrected within-iCBT `z(MBI_logit)` (`n = 611`) is weakly *positive* (`+0.055 [+0.008, +0.102], p = 0.0218` — opposite to P1, non-specific vs. Antidepressant).
- **Other PIPS checks:** Nonsignificant for `iCBT vs. Control` (`n = 698`, `p = 0.674`), Compulsivity (`CIT`, `p = 0.711` interaction / `0.218` within-iCBT), Social Withdrawal (`SW`, `p = 0.322`), and Model-Free control (`MFI`, `p = 0.827`).
- **Wettstein comparator crossover & zero-session sensitivity (`T5z`, `T6z`):** In the exported dataset, `21/323` (`6.5%`) `Medicatie therapie` patients (`16/278` complete pre-post cases) recorded `1–4` CBT (`CGT`) sessions (`mean = 0.16`). Restricting the comparator strictly to `CGT == 0` (`n = 542`) leaves both interactions nonsignificant (`T5z` Total AAQoL `B = +0.756, p = 0.580`; `T6z` Psych Health `B = -0.290, p = 0.848`).
- **Wettstein 4–8y follow-up & missingness:** Long-term 4–8y moderation (`T8`, `n = 154` complete pre+FU of `159` followed up) is nonsignificant (`-1.309 [-4.865, +2.247], p = 0.468`). Within the add-on CBT arm (`n = 288`), post-treatment questionnaire missingness was sparse (`8/288 = 2.8%`; linear probability OLS `p = 0.278`, not equivalent to clinical treatment dropout), and baseline `LP` correlated negatively with recorded CBT sessions (`T9a`, `B = -0.369 [-0.610, -0.128], p = 0.0028` uncorrected; mean `11.45` sessions) in an observational clinic where add-on CBT patients also started with lower baseline `LP` (`38.68` vs. `41.75`, Welch `p = 0.017`).

## Reproducibility

```bash
python3 experiments/07_open_ipd_ef_adhd_moderation_test_start_28Dec2026/scripts/run_ipd_moderation.py
python3 -m unittest experiments/07_open_ipd_ef_adhd_moderation_test_start_28Dec2026/tests/test_ipd_moderation.py -v
```
