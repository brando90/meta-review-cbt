# Which review judgments survived a second assessment? 12-31-2026

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/15_duplicate_source_appraisal_start_31Dec2026/results.md>

**TLDR:** As of 12-31-2026, three of six previously qualifying reviews retained joint credit. The number of explanations they covered fell from five to three of ten. Cognitive components and patient factors lost their original coverage. No treatment estimate changed.

## What was compared

The [plan](PREREG.md) at [73b852c](https://github.com/brando90/meta-review-cbt/commit/73b852c91364036afafbf73fb0f9e437319b73e0) preceded new retrieval and extraction. The readers started at 01:28 CST. We committed the [source manifest](https://github.com/brando90/meta-review-cbt/commit/2104d4508f827271a264cd27d1c6c7a99141053d) at 01:30:59 CST, after they started. Its hashes have remained unchanged. We supplied two separate GPT-6 Codex contexts with the same numbered articles and a [short rubric](rubric.md), withholding the prior labels and the other form. One proceeded in ascending key order and one in descending order. [Both forms were frozen](https://github.com/brando90/meta-review-cbt/commit/c1556004e58973ccd789b526c096b453f06f0917) before aggregation. These are targeted, same-family model extractions. They cannot establish human agreement, full AMSTAR 2 or ROBIS ratings, or correctness. Differences from the earlier pass can reflect the rubric and available attachments as well as the reader.

We recorded [48 dispositions](dispositions.tsv). Of 39 paired texts, 37 were primary syntheses and two were overviews (Gosling, Leichsenring). Nine texts lacked a verifiable file, including four previously seen only in web viewers. We left these unscored. All six earlier qualifying keys were paired. None of the four additional complete texts qualified. We met the prespecified model extraction criterion. Independent clinical adjudication remains open.

## What changed

- R1 retained Ostinelli, R4 retained Ijaz and R8 retained van Ginneken. Each depends on one review. We checked the conditional funnel-plot statement in the first against [Appendix S21](https://ars.els-cdn.com/content/image/1-s2.0-S2215036624003602-mmc1.pdf#page=1109), using the hash in experiment 14. The other reviews respectively discuss sparse studies and assess reporting bias with funnel plots and study tracking. See I15 in both forms.
- R2 lost Matsumoto and Pompoli. Both readings questioned the interpretation of the component comparisons. Pompoli acknowledged limited power to detect interactions and still made specific recommendations (lines 251–255 and 270–275). [Table 3](../../deep-research/sources/mechanisms.md) gives wide credible intervals for remission with both interoceptive exposure and restructuring. We now report that uncertainty beside the claim. For Matsumoto, a [later check](../16_adhd_source_discrepancy_start_31Dec2026/results.md) located the exclusion reasons missing from the readers' packets and clarified conflicting inattention estimates. We left the forms unchanged. Uncertain synthesis and overall interpretation would still prevent qualification.
- R7 lost Williams. One reading questioned the minimum number of completers per arm. The other found a plan for funnel plots without a reported analysis. The text on unstable size-based sensitivity analyses (6591–6593) does not demonstrate that a funnel plot was produced. Only reader B credited Tapp overall. Its named exclusion examples (142–145) do not establish a complete list. The readers differed over sensitivity to outlier removal. In [the original analyses](../../deep-research/sources/patients.md), outlier removal changed the pooled estimates for both the full set and randomized subset. We now specify the selection and scope of therapies in each manuscript.

Across the 37 primary syntheses, 493/555 codes matched, including 26/37 overall judgments and 24/37 judgments on whether the interpretation addressed methodological concerns. The latter is the least concordant field. [All 62 conflicts](conflicts.tsv) remain uncertain under the locked reconciliation rule. The two overviews are shown separately in the ledger and excluded from all primary counts. Identical ratings can share errors. Neither reader supplies ground truth.

Accepting either reader covers 4/10 explanations. Requiring full search details covers 2/10. If every unresolved primary text qualified, joint coverage could reach 7/10 with existing codes and topic assignments fixed. This logical ceiling does not account for appraisal error, unsearched sources or changes to the rubric. This is a census of a purposive register. The fields and reasons overlap. No sampling interval, p-value or multiplicity adjustment applies. New spending was $0.00. No cluster jobs ran.

## Reproduction

Run `python3 experiments/15_duplicate_source_appraisal_start_31Dec2026/appraise.py` from the repository root to verify the outputs. Use `--write` to regenerate and then `render.py` for the tables. [Source preparation](README.md) · [A](A.tsv) · [B](B.tsv) · [Paired cell counts and keys](summary.json) · [Companion document](https://docs.google.com/document/d/1hAh87FjF-ZFVRwlvQUYx4bcy2Qj8Sc4Zn0KptOFiS6c/edit)

## Counts by explanation

Original counts come from the frozen earlier screen. A and B apply the new rubric. Joint applies the reconciliation rule to both forms. Phase adds all three affirmative interpretation answers. Search adds full search credit to Joint. Both imposes both additions. New counts newly available qualifying reviews. The same review can occur in multiple rows.

<!-- Generated tables -->
| Reason | Topic | Paired | Missing | Original | A | B | Joint | Phase | Search | Both | New |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Executive demands | 4 | 2 | 2 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| R2 | Cognitive component | 5 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| R3 | Effect estimates | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| R4 | Response and dropout | 4 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| R5 | Relapse | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| R6 | Harms | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| R7 | Patient factors | 4 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| R8 | Context | 3 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| R9 | Delivery | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| R10 | Mechanism | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

### Implications for the ten claims

- **R1** The surviving review compares adult ADHD treatments. It does not directly test executive function as a moderator of skill use.
- **R2** Neither original review survives. Interactions, precision and inconsistent reporting limit inference about individual components.
- **R3** No change. The trial-level comparison by control condition remains informative even without a qualifying review.
- **R4** The qualifying synthesis concerns adjunctive therapy in resistant depression. General response and dropout rates require other data.
- **R5** No change. Relapse estimates still depend on the follow-up period and which patients first responded.
- **R6** No change. Missing harm reports cannot establish safety. Two primary texts are unresolved.
- **R7** The chronic pain review loses credit. One reading accepts a different synthesis, on intellectual disability. Prognosis and treatment moderation remain distinct.
- **R8** The retained review concerns primary-level workers in low- and middle-income countries. Its implications depend on the service setting.
- **R9** No change. Observational differences between therapists do not establish the effects of changing delivery.
- **R10** No change. Neither temporal mediation nor the specific causal role of cognitive change is established by the audit.

### Exact matches on primary reviews

| Field | Matched | Disagreed | Total |
|---|---:|---:|---:|
| I2 | 37 | 0 | 37 |
| I4 | 37 | 0 | 37 |
| I7 | 33 | 4 | 37 |
| I9 | 37 | 0 | 37 |
| I11 | 36 | 1 | 37 |
| I13 | 34 | 3 | 37 |
| I15 | 35 | 2 | 37 |
| D1 | 33 | 4 | 37 |
| D2 | 32 | 5 | 37 |
| D3 | 34 | 3 | 37 |
| D4 | 27 | 10 | 37 |
| A | 24 | 13 | 37 |
| B | 37 | 0 | 37 |
| C | 31 | 6 | 37 |
| overall | 26 | 11 | 37 |
