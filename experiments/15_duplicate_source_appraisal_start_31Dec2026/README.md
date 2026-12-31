# Duplicate source appraisal, 12-31-2026

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/15_duplicate_source_appraisal_start_31Dec2026/README.md>

**TLDR:** As of 12-31-2026, this folder supplies the documentation analysis for the active clinical review. Keep it here for the manuscript build, checks and outstanding human adjudication.

## Inspect the evidence

Read [the fixed analysis plan](PREREG.md) and [rubric](rubric.md) before comparing forms. The [manifest](sources.tsv) records each digital object identifier (DOI), retrieval disposition, original-file and packet SHA-256 hashes, number of lines and identity check. We checked the titles and author lists of the four papers without machine-readable DOI matches against the existing bibliography. An unsuccessful request means that endpoint did not return an acceptable file on this pass. It leaves the underlying evidence unresolved.

Readers saw the same numbered source texts, checked selected passages using text search and had access to two previously verified supplement locators. Line numbers address the generated text, not a publisher's pagination. A full article in the packet does not mean every line was read. Correlated errors remain possible because the readers share a model family, sources and rubric. Neither is a human rater.

## Recreate the packets

The paper and analysis do not require downloading articles. The project cannot redistribute the source PDFs. To inspect a line reference, place the locally obtained articles at the relative paths from the manifest under the repository's ignored `_build/` directory. Public repository identifiers or DOI links identify the articles. Use Python 3.11, Beautiful Soup 4.14.2, curl and Poppler 26.09.0. Run `python3 experiments/15_duplicate_source_appraisal_start_31Dec2026/prepare.py --fetch` at repository root. This retries the links for the later 13 records and writes a **candidate** manifest to `_build/w4files/manifest.tsv`, leaving the registered material alone. Compare the article and text hashes with the committed manifest before using a line reference. A different edition or extractor may shift lines. The two separate exclusion receipts are in [experiment 14](../14_supplement_credit_start_30Dec2026/receipts.tsv).

## Independent appraisal worksheet

[Download an empty form](blank_appraisal.csv) for each human reviewer. It contains just the 48 keys and DOIs, with space for a source version, access decision, 15 judgments and their locations, clinical relevance and remaining uncertainty. The [rubric](rubric.md) defines the codes. Use the same version of each source and list every supplement inspected. Keep inaccessible sources unscored. Save each completed form separately before comparing the decisions. The two reviewers should work without seeing the model forms or the earlier clinical grades.

For reconciliation, compare evidence locations before resolving any difference. Record what changed, why and which claims were affected. Review matching answers too, especially if the two readers used the same source version. This worksheet reproduces the project indicators. A complete appraisal with the published instruments requires the full tools in addition. No human ratings have been obtained or requested through this repository.
