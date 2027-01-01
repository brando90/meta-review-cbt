# Human appraisal validator results, 12-31-2026

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/17_human_appraisal_validator_start_31Dec2026/results.md>

**TLDR:** As of 12-31-2026 the offline worksheet checks passed 25/25 implementation tests. No human appraisal scores were recorded.

## Implementation tests

Date: 12-31-2026.

Command: `python3 -B experiments/17_human_appraisal_validator_start_31Dec2026/test_validate_appraisals.py -v`

Result: 25/25 tests passed. The suite uses synthetic 48-source fixtures plus one check of the tracked blank worksheet.

Verified counts from the dated receipts and blank form:

- 48 registered sources
- 39 usable full texts, including 35 DOI matches and 4 title-and-bibliography matches
- 9 unresolved sources
- 48 blank worksheet rows whose appraisal cells are empty

The tests cover duplicate source identifiers, unavailable full texts, missing evidence locations, independent reviewer identity, unresolved disagreements, and the absence of model scores on the blank form.

## Scientific outcomes

None. This folder does not reappraise sources, recompute coverage, or change any of the ten clinical judgments. Two independent human appraisals remain pending. Completed forms stay outside the public repository.

## Remaining gate

Have two independent human reviewers complete separate copies of [the blank worksheet](../15_duplicate_source_appraisal_start_31Dec2026/blank_appraisal.csv) before seeing the model forms. Then run the validator on those local files.
