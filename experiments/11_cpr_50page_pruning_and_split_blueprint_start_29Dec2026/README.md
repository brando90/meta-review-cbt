# Experiment 11: Deterministic 50-Page *Clinical Psychology Review* Pruning & Two-Paper Split Blueprint (12-29-2026)

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/11_cpr_50page_pruning_and_split_blueprint_start_29Dec2026/README.md>

**TLDR:** Audits the compiled LaTeX manuscript (`latex/main.tex`, `18` section files, `latex/main.pdf`, and `deep-research/references.bib`) to produce two reproducible, non-destructive venue blueprints (`BLUEPRINT_50PAGE_CPR_AND_POPS_SPLIT_12-29-2026.md`, `results/pruning_split_metrics.json`): **Option A** trims Draft 4.5 into a single `49 <= 50`-page *Clinical Psychology Review* submission (`12,641 -> 9,255` words, `-26.8%`; `110` retained primary anchors, `0` orphaned multi-citation brackets, `5` Elsevier Highlights `<= 78/85` characters, `7` CPR-compliant keywords); **Option B** (Open Question 6) splits Draft 4.5 into a focal *Perspectives on Psychological Science* executive-function/ADHD test-case article (`~5,846` words, `175`-word abstract `<= 200`) and a `39 <= 50`-page *Clinical Psychology Review* umbrella review (`~7,214` words, `186`-word abstract `<= 250`).

## Reproducibility

```bash
python3 experiments/11_cpr_50page_pruning_and_split_blueprint_start_29Dec2026/scripts/build_pruning_and_split_blueprint.py
python3 -m unittest experiments/11_cpr_50page_pruning_and_split_blueprint_start_29Dec2026/tests/test_blueprint.py -v
```
