# Are the credited exclusion lists verifiable? 12-30-2026

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/14_supplement_credit_start_30Dec2026/results.md>

**TLDR:** Both cited files identify excluded studies with reasons. We kept the original ratings and both coverage calculations frozen.

[Plan locked before retrieval](https://github.com/brando90/meta-review-cbt/commit/6c3808efb701d8f425ece9722f66d605bb2d4b99) · [File hashes and locators](receipts.tsv) · [Companion Google Doc](https://docs.google.com/document/d/1hAh87FjF-ZFVRwlvQUYx4bcy2Qj8Sc4Zn0KptOFiS6c/edit)

## As of 12-30-2026

The editorial review prompted this exploratory check after experiment 13 looked for evidence that might improve the coverage of R3. We checked the two primary syntheses whose credit for item 7 depended on a cited supplement. We matched authors and titles to Crossref and checked file identity against each article. The two files support the narrow hypothesis in the plan.

| Review | Evidence in the linked file | Disposition |
|---|---|---|
| [Ostinelli et al.](https://doi.org/10.1016/S2215-0366(24)00360-2), R1 | The [publisher appendix](https://ars.els-cdn.com/content/image/1-s2.0-S2215036624003602-mmc1.pdf) separates included studies in S5 from exclusions in S6. We inspected entries at the beginning, middle and end of S6 (printed pp. 138, 444 and 787). Aarskog 1977 was excluded because the participants were children. Markowitz 2017 was a review. | A. Named exclusions with reasons. |
| [Pompoli et al.](https://doi.org/10.1017/S0033291717003919), R2 | [Supplement 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC6137372.1/S0033291717003919sup001.docx) lists excluded references. We inspected eTable 4 throughout. It pairs identifiers with a category and explanation. Borden 1986 lacked random allocation to the waiting list. Fava 1997 concerned refractory cases. | A. Named exclusions with reasons. |

Both the executive-demand and component explanations rely on allowing supplement credit for one review each and partial search credit for a shared review (Matsumoto). This explains why both can withstand removal of one qualifying synthesis in the permissive analysis but lose coverage under the explicit-only rule. That rule tests sensitivity to the original coding convention. It cannot establish that these lists were absent. This file check does not establish completeness, justify individual decisions, independently appraise bias or demonstrate a treatment effect.

Run `python3 experiments/14_supplement_credit_start_30Dec2026/check_files.py --download` to verify membership, hashes and located examples. Without the flag, the command runs offline and checks the frozen cohort and receipt format. New spending was $0.00.
