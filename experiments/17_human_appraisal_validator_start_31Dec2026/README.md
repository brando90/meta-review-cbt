# Offline human appraisal validator, 12-31-2026

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/17_human_appraisal_validator_start_31Dec2026/README.md>

As of 12-31-2026, the two independent human appraisals are pending. This validator checks whether their documentation is ready for human interpretation of the evidence for each proposed explanation for cognitive behavioral therapy (CBT) failure.

## Inputs and eligibility

The [experiment 15 checkpoint](../15_duplicate_source_appraisal_start_31Dec2026/CKPT_exp15.md) and [source receipts](../15_duplicate_source_appraisal_start_31Dec2026/sources.tsv) at source commit `4a2668137dd1592c325ef48b801dee6d508aff2b` account for 48 sources. The receipts document 39 usable full texts and nine unresolved sources. This is a dated access record. Later retrievals require a separately documented access update. Both reviewers must account for all 48 sources in separate copies of the [blank worksheet](../15_duplicate_source_appraisal_start_31Dec2026/blank_appraisal.csv).

- For the 39 receipt-backed texts, enter `full_text` in `access_disposition` and the same source version identifier in both forms. Use the original file hash from the receipt when reviewing that file. Enter all 15 codes from the [rubric](../15_duplicate_source_appraisal_start_31Dec2026/rubric.md), including interpretation prompts A, B and C. In each accompanying evidence field, enter `rationale | location`. Cite a page, section, line range, table or supplement. For absent reporting, identify the section searched. Identify any inspected supplement in the corresponding evidence field.
- For the nine unresolved sources, enter `unavailable`, leave all appraisal cells blank and document the access gap in `remaining_uncertainty`.
- Give the coordinator two separately saved files and two distinct pseudonymous reviewer IDs. The coordinator supplies the attestation after confirming that the reviewers completed their forms independently before viewing the model forms. The validator checks the supplied IDs and file separation. The coordinator establishes reviewer identity and independence.

## Run offline

From the repository root, use Python 3.10 or later and its standard library.

```bash
python3 -B experiments/17_human_appraisal_validator_start_31Dec2026/validate_appraisals.py check-blank
python3 -B experiments/17_human_appraisal_validator_start_31Dec2026/test_validate_appraisals.py -v
```

Once both appraisals are available, substitute their local paths and pseudonymous IDs.

```bash
python3 -B experiments/17_human_appraisal_validator_start_31Dec2026/validate_appraisals.py validate \
  /path/to/reviewer-a.csv /path/to/reviewer-b.csv \
  --reviewer-a reviewer-a --reviewer-b reviewer-b --attest-independent
```

The validator lists the source and field for every code disagreement that lacks a documented resolution. Compare the original evidence for each disagreement and record the human decision, rationale and effect on the affected claims in a separate local comma-separated value (CSV) file. Its exact header and a synthetic example are below.

```csv
key,field,a_code,b_code,status,decision,rationale,claim_impact
S00,A,Y,N,resolved,U,Both locations checked and reporting remains ambiguous,Retain uncertainty in this interpretation
```

Use `resolved` with a rubric code for the documented decision, or `unresolved` with an empty decision for disagreements still pending. The original codes must match their respective files. Keep rationale and claim impact in both cases. Rerun the same command with `--reconciliation /path/to/reconciliation.csv`. Keep completed forms and reconciliation outside the public repository.

Exit status 0 means the worksheet checks passed. Exit status 1 flags a missing or invalid input, missing attestation or outstanding disagreement. Exit status 2 signals incorrect command usage. The tool reads files and reports completeness and conflict locations. Reviewers still need to check the cited passages, matching codes, the clinical applicability and uncertainty notes, and any implications for the review.

## Verification and scientific status

The suite passed 25 checks, including 24 synthetic tests and one check of the tracked blank worksheet. Every appraisal cell in that worksheet was empty across all 48 sources. The validator uses the dated receipts and the human worksheets. Any revisions to clinical judgments or coverage estimates await independent human appraisal and interpretation. See [results](results.md) for the implementation-test record, kept separate from the pending human appraisals.
