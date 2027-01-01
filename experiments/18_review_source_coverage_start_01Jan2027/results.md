# How much coverage depends on individual reviews? 01-01-2027

As of 01-01-2027, three distinct review sources jointly qualified across **3/10** proposed explanations for cognitive behavioral therapy (CBT) failure. Removing any one of the three reduced coverage to **2/10**. The nine unresolved sources could raise the total to **7/10** under the existing joint rule, with a minimum of **four** additional qualifying sources. Both coverage counts reproduce [Experiment 15](../15_duplicate_source_appraisal_start_31Dec2026/results.md).

## Distinct review sources per explanation

We use the [12-31-2026 aggregate lists](../15_duplicate_source_appraisal_start_31Dec2026/summary.json) from commit `b148519ae65885db01c2286039e1a5062f6cf42d`. Joint credit applies Experiment 15's reconciliation rule to two same-family model extractions. The paired column counts all assigned primary syntheses with both readings. The last column shows the conditional count if every unresolved source qualified under the same rule. All nine unresolved sources remain unscored.

| Explanation | Paired | Unresolved | Jointly credited | Joint source key | Conditional count |
|---|---:|---:|---:|---|---:|
| R1 Executive demands | 4 | 2 | 1 | `ostinelli2025adultnma` | 3 |
| R2 Cognitive component | 5 | 1 | 0 | — | 1 |
| R3 Effect estimates | 7 | 0 | 0 | — | 0 |
| R4 Response and dropout | 4 | 2 | 1 | `Ijaz2018TRD` | 3 |
| R5 Relapse | 3 | 1 | 0 | — | 1 |
| R6 Harms | 1 | 2 | 0 | — | 2 |
| R7 Patient factors | 4 | 0 | 0 | — | 0 |
| R8 Context | 3 | 0 | 1 | `vanginneken2021primary` | 1 |
| R9 Delivery | 8 | 0 | 0 | — | 0 |
| R10 Mechanism | 5 | 1 | 0 | — | 1 |

The [machine-readable graph](coverage.json) has 48 source nodes and 53 primary source–explanation assignments. The 37 paired primary syntheses contribute 44 assignments and the nine unresolved primary syntheses contribute nine. Seven paired sources each occur under two explanations. The two overviews are recorded as excluded nodes with no eligible edges. Each edge retains the applicable published credit flags. All 100 numeric cells in the dated table and all ten published aggregate explanation sets matched.

The original screen covered 5/10 explanations. Model reader A credited sources covering 3/10 (R1, R4 and R8). Model reader B credited sources covering those three plus R7, for 4/10. Accepting credit from at least one reader therefore covered 4/10. Applying the joint reconciliation rule covered 3/10, falling to 2/10 when we also required full search details.

## Single-source removals

Each row removes one source across every explanation to which it was assigned. The table lists all removals with a coverage loss in either scenario. Each listed loss costs one explanation. The other 42 sources have zero effect in both scenarios. The JSON gives all 48 removals under each scenario.

| Removed source key | Observed loss, from 3/10 | Conditional loss, from 7/10 |
|---|---|---|
| `ostinelli2025adultnma` | R1, leaving 2/10 | None |
| `Ijaz2018TRD` | R4, leaving 2/10 | None |
| `vanginneken2021primary` | R8, leaving 2/10 | R8, leaving 6/10 |
| `cuijpers2017components` | None | R2, leaving 6/10 |
| `Vittengl2007Relapse` | None | R5, leaving 6/10 |
| `carlucci2021up` | None | R10, leaving 6/10 |

## Exact minimum number of additional sources

We held the three joint sources fixed and enumerated all 512 subsets of the nine unresolved keys. Selecting a key adds all its assigned explanations in the hypothetical calculation. The denominator stays at ten explanations. A minimum set is a subset with the smallest number of distinct keys that attains the target.

| Coverage target | Exactly, minimum sources | At least, minimum sources | Minimum sets for exact target |
|---|---:|---:|---:|
| 0–2/10 | Infeasible | 0 | 0 |
| 3/10 | 0 | 0 | 1 |
| 4/10 | 1 | 1 | 5 |
| 5/10 | 2 | 2 | 9 |
| 6/10 | 3 | 3 | 7 |
| 7/10 | 4 | 4 | 2 |
| 8–10/10 | Infeasible | Infeasible | 0 |

Of the nine unresolved sources, four are assigned only to already covered explanations (two to executive demands and two to response and dropout). The other five add one explanation each across four uncovered topics. Reaching 7/10 requires `cuijpers2017components` for the cognitive component, `Vittengl2007Relapse` for relapse, `carlucci2021up` for mechanism, and either `Jonsson2014Harms` or `Rozental2017Deterioration` for harms. Each newly coverable explanation needs its own source in this register, which gives the lower bound of four. The two sets just described attain it. The graph has no joint or unresolved assignments that could cover effect estimates, patient factors or delivery in this scenario. The JSON records a witness and the set count for each feasible target under both definitions.

## Interpretation and remaining gate

These are exact descriptive counts for a purposive register, with no sampling interval or significance test. The 7/10 ceiling assumes unchanged topic assignments and jointly credited sources, and that the unresolved sources could qualify under the fixed rule. The four-source minimum expresses what would suffice in that scenario. Eligibility, shared primary studies, model appraisal error, evidence outside the register, and clinical applicability were unmeasured. Source counts describe distinct review records. They provide no estimate of independent primary evidence or of treatment effects.

The remaining project gate is two independent human appraisals for each accessible source, explicit dispositions for all 48 records, and documented reconciliation of discrepancies that affect conclusions. See the [existing gate and validator](../17_human_appraisal_validator_start_31Dec2026/README.md). This retrospective analysis uses the 12-31-2026 access statuses and can run with all nine sources still unresolved.

## Implementation and reproduction

The [preregistration](PREREG.md) was committed before computation in `a2cd073`. The [analysis](analyze.py) reads the two pinned aggregate files through local Git, including in a sparse worktree. Python uses only its standard library. From the repository root, verify the recorded output and run the tests.

```bash
python3 -B experiments/18_review_source_coverage_start_01Jan2027/analyze.py --check
python3 -B experiments/18_review_source_coverage_start_01Jan2027/test_analyze.py -v
```

The test suite passed 13/13 checks, comprising 10 synthetic tests and three dated-receipt tests. The latter verify the published counts, graph and removal totals, and the minima using a separate enumeration. The output check verifies byte-for-byte reproduction and the published coverage endpoints. To regenerate, run `analyze.py` without `--check` and redirect standard output to `coverage.json` in this experiment folder.

During QA on 01-01-2027, we built and inspected the eight-page evidence-screen companion in a temporary copy. The repository checks passed with one exclusion. We omitted Experiment 15's `test_raw_to_paper` because it requires the sealed model forms. Experiment 18 uses only the two published aggregate files.
