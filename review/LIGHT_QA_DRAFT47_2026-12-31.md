# Draft 4.7 Light QA, 12-31-2026

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/review/LIGHT_QA_DRAFT47_2026-12-31.md>

**TLDR:** Stanford Claude returned **PASS WITH FIXES**, with zero critical, three moderate and six minor findings. We addressed all nine. Independent human clinical appraisal remains pending.

## Review scope

Light quality assurance (QA), 1 model, 1 stage. Claude Opus 5.5 reviewed [the Codex changes from a68d4d9 through 13a1f7f](https://github.com/brando90/meta-review-cbt/compare/a68d4d9...13a1f7f) read-only. The reviewer reproduced the reported counts from both sealed forms, checked the plan and source records, inspected Figure 3, and checked both anonymous copies. The later [blank worksheet](../experiments/15_duplicate_source_appraisal_start_31Dec2026/blank_appraisal.csv) and the final edits received deterministic checks only. No second model stage ran.

## Findings and resolution

| Severity | Concern | Resolution |
|---|---|---|
| Moderate | The clinical grades in Table 1 could be confused with the repeat appraisal. | The note distinguishes the unchanged clinical judgments from three of ten topics with a qualifying synthesis. |
| Moderate | The brief abstract omitted the repeat assessment. | It now gives three of six and flags pending human review. |
| Moderate | The brief obscured the one positive reading for patient factors. | Page 2 distinguishes the two topics and names the main reasons for uncertainty. |
| Minor | The papers omitted the missing-file bound. | Both drafts and the brief give seven of ten conditional on the fixed ratings and indicate the remaining component review. |
| Minor | The 394-trial comparison could be read as entirely low risk. | The brief distinguishes 119 low-risk trials from 394 total. The verifier checks both against experiment 10. |
| Minor | The appendix sensitivity result needed a warning. | Experiment 16 and the report separate the unused sensitivity estimate from the main figure and flag the adjacent inconsistent interval. The download check verifies both printed rows. |
| Minor | The manifest was committed after extraction began. | Experiment 15 distinguishes the plan before retrieval, reader start at 01:28 CST, manifest commit at 01:30:59 and form sealing before aggregation. |
| Minor | The named copy omitted an email address. | This was intentional for public distribution. The venue notes reserve contact details for the private title page. |
| Minor | The brief counted only the two original supplements. | It now describes the third exclusion check and explains that neither reader had the supplement. |

We also checked the [panic component estimates](../deep-research/sources/mechanisms.md) and [patient-factor analyses](../deep-research/sources/patients.md) in the source packets. The two manuscripts now clarify the imprecision of the component estimates and the role of outlier removal. All original codes, decisions and treatment estimates remain intact.

## Deterministic checks

- The two frozen plans and all five entries in the experiment 15 seal match. All 39 article hashes and their 39 numbered-text hashes match the manifest.
- The two forms, reconciled register, 62 unresolved fields, result tables and clinical coverage recompute. The three published files for the ADHD check match the receipts.
- `make test`, `make screen`, `make check-paper` and `python3 -m pytest -q` pass. Pytest reports 48 tests and 11 subtests. The number verifier passes 88 checks and rejects 16 deliberate errors.
- The brief has 8 pages including references. The journal copy has 37 pages. The full draft has 85 pages and the report 14. The two anonymous PDFs passed text, link and metadata checks.
