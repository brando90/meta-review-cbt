# Why Does CBT Fail? A Critical Review of Ten Proposed Explanations

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/README.md>

**TLDR:** As of 12-30-2026, every explanation for why cognitive behavioral therapy (CBT) may fail had a full-text review in a targeted register. Only five of ten had a primary synthesis meeting both documentation criteria. The [35-page anonymous draft](latex/cpr.pdf) fits the ordinary length limit. **Hold submission.**

[Full Draft 4.6, 83 pages](latex/main.pdf) · [Technical report, 12 pages](review/mega_tech_report/mega_tech_report.pdf) · [Companion Google Doc](https://docs.google.com/document/d/1hAh87FjF-ZFVRwlvQUYx4bcy2Qj8Sc4Zn0KptOFiS6c/edit) · [Claim map](review/claim_evidence_map.md) · [Venue notes](review/venue.md) · [Experiment log](experiments/LOG.md) · [Light QA](review/LIGHT_QA_DRAFT46_2026-12-30.md) · [Verification history](deep-research/VERIFICATION.md)

## Readiness as of 12-30-2026

**Clinical Psychology Review 6/10 · Perspectives on Psychological Science 5/10 · Award NO.** These are editorial judgments on the current drafts. Clinical Psychology Review is the primary target because the paper compares clinical outcomes, treatment components and delivery across conditions. The [journal's ordinary 50-page budget](https://www.sciencedirect.com/journal/clinical-psychology-review/publish/guide-for-authors) includes tables and references. We kept the long paper and built a separate, double-spaced reading copy with unnumbered headings, clinical implications and [five highlights](latex/highlights.txt). The title page, journal-specific formatting and the final search update still require review. The [Perspectives audience](https://www.psychologicalscience.org/publications/perspectives/pps-submissions) would need a stronger general theory of skill transfer. ICML 2027 is outside the intended discipline.

**#1 blocker experiment [p 8/10]** Independently duplicate the appraisal of the 48-review register against source documents. Record item-level reasons, disagreements, the three final ROBIS questions and the effect of adjudication on each of the ten conclusions. Keep a review unresolved if its text is inaccessible. Reconsider readiness when all 48 dispositions are explicit, both raters have assessed each accessible source, and every changed conclusion is reconciled. These are project criteria for confidence. They are not journal requirements. Clinical review and author approval remain pending.

[Experiment 14](experiments/14_supplement_credit_start_30Dec2026/results.md) verified named exclusions with reasons in both credited supplements. The executive and component coverage results still depend on partial search credit for a shared review.

As of 12-31-2026, [Experiment 15](experiments/15_duplicate_source_appraisal_start_31Dec2026/PREREG.md) tests whether the reviews supporting each explanation retain their documentation status when two fresh readers inspect the sources.

[Experiment 16](experiments/16_adhd_source_discrepancy_start_31Dec2026/PREREG.md) checks an inconsistent effect estimate and exclusions in the review shared by the executive and component explanations.

## Ranked evidence and experiments

We rank work by its effect on the current interpretation. Brackets give 95% confidence intervals for effect estimates. Counts, document checks and logical bounds have no sampling interval or p-value. Commit links identify the source milestone. The [12-30-2026 correction](https://github.com/brando90/meta-review-cbt/commit/88ee1f69acff414958630b2804e262a057821985) aligns the anxiety subgroup with the original analysis file and figure.

| Rank | Experiment Folder & Commit | Reviewer Objection Tested | Measured Result (n, CI/p) | Section/Appendix Placement |
|---:|---|---|---|---|
| 1 | [12_review_coverage_and_cpr_build_start_30Dec2026](experiments/12_review_coverage_and_cpr_build_start_30Dec2026/) [`e69b778`](https://github.com/brando90/meta-review-cbt/commit/e69b77891f3c5aea6a436573967b63688ef19b1a) | Does every explanation have a review meeting both documentation criteria? | 6/33 primary syntheses covered 5/10 reasons, 3/10 under explicit credit. Best case 9/10. The 35-page copy retains 110/110 planned anchors. | Methods, Table 1 and anonymous copy |
| 2 | [10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026](experiments/10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026/) [`9e292b0`](https://github.com/brando90/meta-review-cbt/commit/9e292b08ae29111ffa49864524e28bae0a20f6ee) | Does benefit survive stricter comparisons? | 66 low-risk depression trials without waitlists, g = 0.59 [0.41, 0.76]. Three anxiety trials, g = 0.29 [−0.46, 1.03]. Pooled response 40.0% [36.9%, 43.2%], k = 271. | Efficacy and response, short Table 2 and Figure 1 |
| 3 | [13_exclusion_list_trace_start_30Dec2026](experiments/13_exclusion_list_trace_start_30Dec2026/) [`e69b778`](https://github.com/brando90/meta-review-cbt/commit/e69b77891f3c5aea6a436573967b63688ef19b1a) | Would an individual exclusion list change the appraisal of effect estimates? | 2/3 sets of supporting materials inspected showed included studies. One attachment was inaccessible. No rating changed. | Methods and supporting files |
| 4 | [14_supplement_credit_start_30Dec2026](experiments/14_supplement_credit_start_30Dec2026/) [`e69b778`](https://github.com/brando90/meta-review-cbt/commit/e69b77891f3c5aea6a436573967b63688ef19b1a) | Do the credited exclusion lists actually identify excluded studies? | 2/2 files named exclusions with reasons. The original sensitivity rules remain fixed. | Methods and supporting files |
| 5 | [09_oa_amstar2_robis_r1_r10_and_cca_overlap_start_29Dec2026](experiments/09_oa_amstar2_robis_r1_r10_and_cca_overlap_start_29Dec2026/) [`9e292b0`](https://github.com/brando90/meta-review-cbt/commit/9e292b08ae29111ffa49864524e28bae0a20f6ee) | Are reviews independent and fully appraised? | 35/48 full-text records. Trial overlap by corrected covered area was 19.33% in three depression sources and 12.00% in six anxiety sources. Preliminary judgments only. | Methods, full Table 2 |
| 6 | [07_open_ipd_ef_adhd_moderation_test_start_28Dec2026](experiments/07_open_ipd_ef_adhd_moderation_test_start_28Dec2026/) [`8e739c2`](https://github.com/brando90/meta-review-cbt/commit/8e739c2811900123a4121fbc8cedc5e48d601416) | Does poorer planning predict poorer outcomes? | 1,252 distinct primary records from 1,401 in two observational cohorts. Four adjusted tests, Holm p = .744–1.000. Component effects remain open. | Executive function and moderators |
| 7 | [05_r7_pubmed_screen_and_candidate_integration_start_27Dec2026](experiments/05_r7_pubmed_screen_and_candidate_integration_start_27Dec2026/) [`d395212`](https://github.com/brando90/meta-review-cbt/commit/d395212e58659283246100669c6803cf7c927a3a) | Did a second search find studies overlooked in the original screen? | 93/93 PubMed-only records screened at title and abstract level. Two protocol follow-ups resolved. | Methods and evidence-screen companion |
| 8 | [06_quantitative_attenuation_and_failure_audit_start_27Dec2026](experiments/06_quantitative_attenuation_and_failure_audit_start_27Dec2026/) [`d395212`](https://github.com/brando90/meta-review-cbt/commit/d395212e58659283246100669c6803cf7c927a3a) | Can readers trace the numerical comparisons? | 23 published benchmarks. Removal of a component across 16 depression studies favored full treatments, g = 0.21 [0.03, 0.39]. | Components and full Figures 1–2 |
| 9 | [08_prisma_prior_protocol_and_amstar2_robis_audit_start_28Dec2026](experiments/08_prisma_prior_protocol_and_amstar2_robis_audit_start_28Dec2026/) [`8e739c2`](https://github.com/brando90/meta-review-cbt/commit/8e739c2811900123a4121fbc8cedc5e48d601416) | Was the whole review registered and independently screened? | 10/24 full texts in the first audit. Protocol drafted, registration and duplicate review pending. | Methods and protocol |
| 10 | [11_cpr_50page_pruning_and_split_blueprint_start_29Dec2026](experiments/11_cpr_50page_pruning_and_split_blueprint_start_29Dec2026/) [`9e292b0`](https://github.com/brando90/meta-review-cbt/commit/9e292b08ae29111ffa49864524e28bae0a20f6ee) | Was the 50-page proposal tested in a rendered paper? | 49 pages projected from the 81-page baseline. Experiment 12 tested a new edit with all 110 planned sources. | Historical editorial plan |
| 11 | [03_clinical_goals_engagement_and_timing](experiments/03_clinical_goals_engagement_and_timing/) [`3566d92`](https://github.com/brando90/meta-review-cbt/commit/3566d929f2843faf064dcad7ac5aacb48d9f852c) | Can clinical experience establish a mechanism? | Conceptual assessment only. No clinical effect estimated. | Goals, delivery and mechanism |
| 12 | [02_cbt_are_the_reviewers_so_of_course_it_has_the_most_evidence_most_accepted](experiments/02_cbt_are_the_reviewers_so_of_course_it_has_the_most_evidence_most_accepted/) [`28a0b20`](https://github.com/brando90/meta-review-cbt/commit/28a0b20be923fedb82f792e6df3b107064971302) | Does research volume establish editorial suppression? | No direct demonstration of CBT-specific suppression. No pooled test. | Efficacy and bias |
| 13 | [01_1st_principles_evolutionary_argument_against_cbt](experiments/01_1st_principles_evolutionary_argument_against_cbt/) [`a116b91`](https://github.com/brando90/meta-review-cbt/commit/a116b916d50b10919ce95f7449ea4d7334a51c89) | Can evolutionary reasoning rank treatments? | No treatment effect estimated. Behavioral practice remains a testable prediction. | Mechanisms and predictions |
| 14 | [04_cbt_limits_outline_personal_communication_start_25Oct2026](experiments/04_cbt_limits_outline_personal_communication_start_25Oct2026/) [`f66695e`](https://github.com/brando90/meta-review-cbt/commit/f66695ed43e41b327a42eadb8f7154ce3070e5f8) | Which early proposals count as evidence? | Historical planning only. No outcome data. | Archive only |

## What the findings support

The review covers executive demands, cognitive restructuring, inflated effects, non-response and dropout, relapse, harm reporting, patient characteristics, context, delivery and mechanisms. Adult attention-deficit/hyperactivity disorder (ADHD) is the most developed case study. Many limits occur across psychotherapies.

- [Experiment 12](experiments/12_review_coverage_and_cpr_build_start_30Dec2026/results.md) tests how much review coverage survives two documentation rules. We excluded two overviews from 35 full-text records. Six of the remaining 33 cleared the seven selected AMSTAR 2 items, and 16 had low concern throughout the Risk of Bias in Systematic Reviews (ROBIS) fields. Six met both. The preliminary overall label matched the highest domain concern in 35/35. This cannot substitute for independent judgments.
- The [retrieval ledger](experiments/12_review_coverage_and_cpr_build_start_30Dec2026/retrieval.csv) documents four more complete files, four web texts without verifiable file hashes and five unresolved articles. These remain separate from the frozen counts. [Experiment 13](experiments/13_exclusion_list_trace_start_30Dec2026/results.md) checks whether the apparent gap for comparator bias could reflect a missed exclusion list.
- [Study-level and participant-level analyses](experiments/10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026/results.md) show larger treatment estimates against waitlists. The indirect depression comparison with behavioral activation was inconclusive (120 trials, difference in g = 0.08 [−0.22, 0.37], adjusted p = .604). Four observational models met a partial-correlation equivalence margin of 0.20. Only one met 0.10. These estimates cannot identify a causal interaction with restructuring.
- Across the full sets of 135 anxiety trials and 259 depression trials, less precise studies reported larger effects. [Extrapolation to zero standard error](experiments/10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026/results/public_sensitivity_summary.json) gave g = 0.17 [−0.003, 0.35] and 0.18 [0.03, 0.33], respectively. True differences among trials could also produce asymmetry.
- The original searches were selective. The [evidence-screen companion](evidence-screen/protocol.md) preserves the earlier protocol and search receipts. The [source notes](deep-research/sources/) distinguish reading levels. The [original draft](evidence-screen/sources/blog-original.md) supplies questions, without evidentiary weight.

## Build and verify

Run these commands at the repository root with the project Python dependencies, TeX Live, latexmk and Poppler available.

```bash
make check-paper
make screen
make test
python3 -m pytest -q
python3 scripts/verify_numbers.py --self-test
python3 experiments/12_review_coverage_and_cpr_build_start_30Dec2026/audit_coverage.py
python3 experiments/12_review_coverage_and_cpr_build_start_30Dec2026/render_table.py
python3 experiments/13_exclusion_list_trace_start_30Dec2026/check_receipts.py --download
python3 experiments/14_supplement_credit_start_30Dec2026/check_files.py --download
```

The named manuscript is in [latex/main.tex](latex/main.tex), the anonymous reading copy in [latex/cpr.tex](latex/cpr.tex). Both use the same [bibliography](deep-research/references.bib), review coverage table and underlying analyses. The technical report is assembled from [dated result files](review/mega_tech_report/results/). No manuscript has been submitted.
