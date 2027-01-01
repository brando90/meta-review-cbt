# Review-source coverage and sensitivity analysis, 01-01-2027

As of 01-01-2027. Retrospective analysis of the cognitive behavioral therapy (CBT) review's frozen source register. This plan precedes the new graph and subset calculations. The published coverage checks were known when the plan was written.

## Inputs and estimands

Use `experiments/15_duplicate_source_appraisal_start_31Dec2026/summary.json` and `results.md` from `b148519ae65885db01c2286039e1a5062f6cf42d`. Read the aggregate lists only for source and topic assignments. Each published source key identifies one review across all ten explanation rows. Treat paired primary syntheses, unresolved primary syntheses and excluded overviews as disjoint groups. Preserve published documentation-rule credit as edge attributes and use `joint` as the primary definition of observed support. Report distinct jointly credited sources per explanation, the number of explanations with at least one such source (denominator 10), and counts under the other published rules for context. Record the number of sources and edges separately.

Remove each registered source once from all its incident edges. Report which explanations lose all jointly credited support and the drop in total coverage. Repeat the removal under the conditional scenario where all unresolved primary sources qualify, to show which sources are necessary for the ceiling. Overviews are excluded throughout.

Keep the observed joint sources fixed. Enumerate every subset of the nine unresolved keys and add the selected keys' entire topic sets only in that hypothetical calculation. For targets 0 through 10, compute the minimum number of additional distinct sources to reach exactly the target and to reach at least the target. Mark infeasible targets and give a deterministic witness for each feasible minimum. Also report the source keys required in every minimum subset for the ceiling. Count additional sources once even if a key covers multiple topics. Never assign observed credit to an unresolved key.

## Checks and interpretation

Cross-check each explanation's published paired, missing and credit counts against the dated report. Validate that per-explanation key unions reproduce their overall lists and that excluded overviews have no eligible edges. Reproduction requires the computed observed and ceiling explanation sets to match the aggregate sets and the reported 3/10 and 7/10. Report any mismatch explicitly. Test repeats across explanations, single-source losses, alternate support, infeasible targets, exact versus threshold coverage, and exclusion of overviews with synthetic fixtures. Verify reproducibility from the pinned Git objects offline.

These are exact counts and conditional bounds for a purposive register. No sampling interval or significance test applies. The ceiling assumes fixed topic assignments, fixed observed credit and possible eligibility of unresolved primary sources under the same rule. Access and eligibility are unverified for those sources, and the all-eligible scenario gives no probability of attaining the ceiling. Shared primary studies, appraisal errors, human agreement, unsearched reviews and clinical effects are outside the estimand. The observed credit comes from same-family model extractions. Independent human appraisal remains pending.
