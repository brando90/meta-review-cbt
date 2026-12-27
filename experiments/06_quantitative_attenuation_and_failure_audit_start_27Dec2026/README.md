# Experiment 06: Quantitative Audit of Effect-Size Attenuation and Patient-Level Failure Rates (12-27-2026)

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/06_quantitative_attenuation_and_failure_audit_start_27Dec2026/README.md>

**TLDR:** Compiles a reproducible, DOI-verified table (`data/verified_benchmarks.csv`) of published meta-analytic point estimates already cited in the manuscript and renders two publication-ready figures (`latex/figures/fig1_attenuation_and_components.pdf` and `latex/figures/fig2_failure_cascade.pdf`) illustrating comparator/bias attenuation (R2–R3) and patient-level dropout, non-remission, relapse, deterioration, and harm-monitoring rates (R4–R6). This is a structured visual audit of published estimates, **not** a new pooled meta-analysis across overlapping reviews.

## Reproducibility

```bash
python3 experiments/06_quantitative_attenuation_and_failure_audit_start_27Dec2026/scripts/build_audit_figures.py
python3 -m unittest experiments/06_quantitative_attenuation_and_failure_audit_start_27Dec2026/tests/test_benchmarks.py
```

## Safeguards

- Every row in `data/verified_benchmarks.csv` maps to a Crossref-verified BibTeX key in `deep-research/references.bib`, checked automatically by `tests/test_benchmarks.py`.
- Error bars are drawn **only** where the source abstract or full-text passage explicitly reports a 95% confidence interval (`ci_low`, `ci_high`). Estimates without a source-reported 95% CI in the repo's verified notes are shown as point markers without fabricated intervals.
- Values come from separate meta-analyses with overlapping primary trials and different disorder mixes; no cross-review average is computed.
