# Draft 4.6 editorial and methods review, 12-30-2026

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/review/LIGHT_QA_DRAFT46_2026-12-30.md>

**TLDR:** As of 12-30-2026, the reviewer requested fixes. We addressed all seven findings and reran deterministic checks. Hold submission pending independent appraisal and clinical review.

## Scope

Light QA, **1 model, 1 stage**. Stanford Claude Opus 5.5 reviewed the Codex changes from Wave 2 (`9e292b0`) through `8e4890d`. The reviewer checked the plans, article coverage, trial data, anonymity and interpretation. This review was read-only. The authoring agent made the corrections and ran the subsequent file checks. No second model pass or independent clinical rating took place.

## Findings and disposition

| Finding | What changed |
|---|---|
| Important. The older-adult pilot conflated skill ratings with post-treatment quality. | Checked [Johnco et al.](https://pubmed.ncbi.nlm.nih.gov/24828838/) and corrected the [evidence notes](../deep-research/sources/ef.md) and both papers. In 44 participants, flexibility predicted therapist ratings and distress relief. Neither post-treatment restructuring quality nor overall outcome showed that association. |
| Important. The short paper omitted small-study sensitivity results. | The abstract reports the depression extrapolation. Both papers report the two Egger tests and the regression estimates at zero standard error. In [the stored trial output](../experiments/10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026/results/public_sensitivity_summary.json) these are g = 0.17 [−0.003, 0.35] for anxiety and 0.18 [0.03, 0.33] for depression. They come from the full sets of 135 and 259 trials. Variation in true effects may bias extrapolation. |
| Important. The short copy lacked a dedicated limitations section and sufficient coding detail. | Added limitations, disclosure of one AI-assisted coding pass without independent appraisal, and the secondary analyses to the declarations. The build checks these disclosures. |
| Minor. The word “robust” obscured variation in depression trials. | The 66 restricted trials are described by a moderate average with a 95% prediction interval of −0.61 to 1.79 for another trial. The short conclusion also qualifies the three-study anxiety result. |
| Minor. Timing of the coverage plan was unclear. | Stated that the original annotations were known before the criteria were fixed for reanalysis. The overall review lacks prospective registration. |
| Minor. The supplement check only looked for possible gains in coverage. | [Experiment 14](../experiments/14_supplement_credit_start_30Dec2026/results.md) examined both credited supplements after committing its own plan. Both identified excluded studies with reasons. The shared review still needs partial search credit. Neither sensitivity result was rescored. |
| Minor. The claim map implied cause. | [Rows 49 and 50](claim_evidence_map.md) limit conclusions to fitted observational associations and differences between studies. |

The reviewer also noted an anxiety interval clipped by the old axis, already fixed in [the figure commit](https://github.com/brando90/meta-review-cbt/commit/8e4890d2a3746dd7789d8b34b41acbd3dd9826e2). A regression test checks all 13 plotted intervals. The [post-review build](https://github.com/brando90/meta-review-cbt/commit/e69b77891f3c5aea6a436573967b63688ef19b1a) includes the corrections.

## Deterministic checks

- `make check-paper`, `make screen` and `make test` passed. The [anonymous copy](../latex/cpr.pdf) has 35 pages with all 110 planned sources plus two, a 222-word abstract, seven keywords and five highlights. The [named paper](../latex/main.pdf) has 83 pages, the [technical report](mega_tech_report/mega_tech_report.pdf) 12 and the evidence companion eight.
- The paper logs and report had no overfull boxes or undefined references. We inspected rendered pages, checked text coordinates against page boundaries and scanned the anonymous copy's text, metadata, URLs and decoded streams for identifiers. The public repository and named paper identify the author.
- `python3 -m pytest -q` passed 42 tests and 11 subtests. `python3 scripts/verify_numbers.py --self-test` passed 69 checks and caught 11 deliberate errors. Online receipt checks matched five files for experiment 13 and two for experiment 14. Carpenter Table S1 remains unresolved.
- The 48-record input stayed frozen. The 13 originally unassessed reviews remain unscored in these counts. There was no new participant analysis, model scoring, cluster use, journal submission or new paid spending.
