# Review coverage and manuscript length, 12-30-2026

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/12_review_coverage_and_cpr_build_start_30Dec2026/results.md>

**TLDR:** Five of ten explanations had a review meeting both documentation criteria. Only three retained one under the stricter rule. Even crediting all 13 missing reviews cannot fill the gap for comparator and measurement bias.

[Companion Google Doc](https://docs.google.com/document/d/1hAh87FjF-ZFVRwlvQUYx4bcy2Qj8Sc4Zn0KptOFiS6c/edit) · [Plan committed before reanalysis](https://github.com/brando90/meta-review-cbt/commit/4f402eb2d081b8120e2c0fc3765dcc9daa3eb326) · [All decisions and keys](coverage.json)

## As of 12-30-2026

We reused 35/48 full-text records from experiment 09. Two were overviews of other reviews, leaving 33 primary syntheses. Six met the seven-item AMSTAR 2 documentation rule, 16 had low concern on all four Risk of Bias in Systematic Reviews (ROBIS) domains and a low preliminary overall label, and six met both. All 35 preliminary labels matched the highest domain concern. This agreement gives no evidence that anyone independently assessed the three Phase 3 questions.

| Reason | Rated primary | Unknown | Seven items | All ROBIS fields low | Both | Explicit only, both | Upper bound, both |
|---|---:|---:|---:|---:|---:|---:|---:|
| R1 Executive demands | 4 | 2 | 2 | 3 | 2 | 0 | 4 |
| R2 Cognitive contribution | 4 | 2 | 2 | 2 | 2 | 0 | 4 |
| R3 Comparator and measurement bias | 7 | 0 | 0 | 3 | 0 | 0 | 0 |
| R4 Response and dropout | 3 | 3 | 1 | 1 | 1 | 1 | 4 |
| R5 Relapse | 3 | 1 | 0 | 1 | 0 | 0 | 1 |
| R6 Harms | 1 | 2 | 0 | 0 | 0 | 0 | 2 |
| R7 Patient characteristics | 4 | 0 | 1 | 3 | 1 | 1 | 1 |
| R8 Context | 3 | 0 | 1 | 2 | 1 | 1 | 1 |
| R9 Delivery | 7 | 1 | 0 | 2 | 0 | 0 | 1 |
| R10 Mechanism | 3 | 3 | 0 | 1 | 0 | 0 | 3 |

Every row uses fixed reason assignments. A review can occur in multiple rows. The permissive rule credits partial documentation and references to exclusion supplements. Explicit-only requires Yes, allowing a genuine no-meta-analysis exemption under either rule. This differs from experiment 09's supplement-only sensitivity. Coverage was 5–9/10 under the permissive rule and 3–9/10 under the explicit rule, bounding unknowns by none versus all. Only R1 and R2 retained coverage after removing any single qualifying review, and neither did under the explicit rule. The R3 records all have counts alone for study exclusions, including the three low-concern primary syntheses. This finding depends on the recorded fields. We followed up both the [recorded gap](../13_exclusion_list_trace_start_30Dec2026/results.md) and the [supplement credit for R1 and R2](../14_supplement_credit_start_30Dec2026/results.md). Both credited files identify individual exclusions with reasons. A shared review also received partial search credit. The check concerns reporting, not efficacy or the direction of a review's findings.

[Retrieval ledger](retrieval.csv) and [evidence by item and domain](../../deep-research/sources/12-review-retrieval.md). We located four complete PDFs and four viewer texts with methods and results. Direct file requests failed for the latter, so no file hashes are available for them. Five records remain unresolved. These eight evidence notes cannot substitute for duplicate appraisal and leave all 13 unknown in the frozen analysis.

Run `python3 experiments/12_review_coverage_and_cpr_build_start_30Dec2026/audit_coverage.py` from the root. The script rejects a changed source blob. The denominator is a purposive register. These are exact descriptive counts and logical bounds, without sampling intervals or p-values. New spend was $0.00. The anonymous [single-paper build](../../latex/cpr.pdf) occupies 35 pages including references, with 112 cited keys. It retains all 110 planned anchors, adds a correction and a stress experiment, and uses a new condensed narrative. The 49-page projection was for a different edit. The full [named paper](../../latex/main.pdf) occupies 83 pages. Run make check-paper to verify both, including the 222-word abstract, seven keywords and five highlights (maximum 76 characters). Both copies use the stored three-trial anxiety subgroup and the 66-trial depression interval without double rounding. Clinical Psychology Review remains the intended venue. These are editorial checks, without independent appraisal or submission approval.
