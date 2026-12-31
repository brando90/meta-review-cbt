# Excluded-study documentation, 12-30-2026

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/13_exclusion_list_trace_start_30Dec2026/results.md>

**TLDR:** Two supplements contained information on included studies. The third attachment remained inaccessible. We found no basis for upgrading the original appraisal. The hypothesis remains unresolved for Carpenter.

[Prospective plan for this follow-up](https://github.com/brando90/meta-review-cbt/commit/88ee1f69acff414958630b2804e262a057821985) · [File receipts](receipts.tsv) · [Companion document](https://docs.google.com/document/d/1hAh87FjF-ZFVRwlvQUYx4bcy2Qj8Sc4Zn0KptOFiS6c/edit)

## As of 12-30-2026

We selected the three reviews after seeing the [coverage analysis](../12_review_coverage_and_cpr_build_start_30Dec2026/results.md). Each had low concern throughout the available Risk of Bias in Systematic Reviews fields and failed the permissive seven-item rule solely on documentation of excluded studies. We checked article titles and identifiers against the cited reports. An aggregate flow diagram cannot tell a reader which study was excluded for which reason.

| Review | Materials inspected | Item 7 disposition |
|---|---|---|
| [Cuijpers et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9840507/) | Selection and inclusion of studies, [Open Science Framework project](https://osf.io/a6p3w/), protocol, separate forest plot and supplementary information. Appendices I–III cover included studies, references and aggregate characteristics. Later appendices report analyses. All three downloaded file hashes matched the repository metadata. | C. Counts only in inspected materials. |
| [Plessen et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10035781/) | Findings, supplemental contents, eTables 1–2, eMethods 1–3, [project file index](https://osf.io/mtx8a/) and raw workbook structure. The tables describe included studies. The workbook contains study contrasts and outcomes. The method supplement covers search terms, model choices and deviations from protocol. | C. Counts only in inspected materials. |
| [Carpenter et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5992015/) | Study Flow and Characteristics describes Figure 1 as counts and reasons, and Table S1 as study characteristics. The publisher attachment returned an access error. PubMed Central delivered HTML instead of a document and its public storage index had no supplementary file. [Registration](https://www.crd.york.ac.uk/PROSPERO/view/CRD42016050841) returned a web application shell. Europe PMC flagged supplementary material, but its public endpoints returned errors. | D. Unresolved. We could not inspect Table S1. |

Failure to locate an exclusion list does not demonstrate its absence. A reviewer who obtains an additional appendix can check whether it identifies potentially eligible excluded studies and gives individual reasons. This qualitative check neither updates the frozen records nor validates the effect estimates. No statistical inference, new model scores or paid calls. Cost $0.00.

Run `python3 experiments/13_exclusion_list_trace_start_30Dec2026/check_receipts.py` at the repository root. Add `--download` to compare the accessible public files against recorded SHA-256 hashes. A digest match establishes file identity only.
