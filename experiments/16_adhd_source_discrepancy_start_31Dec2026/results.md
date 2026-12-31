# Resolving an ADHD component estimate, 12-31-2026

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/16_adhd_source_discrepancy_start_31Dec2026/results.md>

**TLDR:** As of 12-31-2026, Figure 3 and the abstract agree on the problem-solving estimate for inattention. The Results paragraph is internally inconsistent. Appendix 5 lists excluded trials with reasons.

## Which number should the paper use?

In [Matsumoto and colleagues](https://doi.org/10.1136/bmjment-2024-301303), the inattention column of [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11683884.1/bmjment-27-1-g003.jpg) draws on 32 trials. This is the size of the network for that outcome. It does not count trials directly randomizing problem solving. The full review included 43 trials.

| Source in the same paper | Incremental standardized mean difference | Reported 95% confidence interval |
|---|---:|---:|
| Abstract | 0.42 | 0.01 to 0.83 |
| Results paragraph | 0.98 | 0.001 to 0.83 |
| Figure 3, problem-solving row, inattention | 0.42 | 0.01 to 0.83 |
| Appendix 23, p. 85, sensitivity analysis excluding studies at high risk of bias | 0.43 | 0.30 to 0.83 |

The point estimate in the Results paragraph exceeds its own upper limit. We used the primary figure as specified in the [plan](PREREG.md). We did not use the last row for inference. Its sensitivity interval is asymmetric, which alone need not imply an error. The adjacent relaxation row in [Appendix 23, p. 85](https://pmc-oa-opendata.s3.amazonaws.com/PMC11683884.1/bmjment-27-1-s001.pdf#page=85) places its estimate outside its printed interval, so the supplementary table also warrants verification. We found no linked correction in the [Crossref record](https://api.crossref.org/works/10.1136/bmjment-2024-301303) or the article XML. This does not establish the authors' intended correction. The comparison assumes additive effects and includes multiple ages. It cannot identify a causal effect of restructuring in adults with attention-deficit/hyperactivity disorder (ADHD).

## Can we trace exclusions?

The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC11683884.1/bmjment-27-1-s001.pdf) groups included and excluded trials in Appendix 5. We found individual reasons at the three planned locations. Entry 1 on p. 19 had no cognitive behavioral therapy component, entry 51 on p. 27 did not evaluate its effects and entry 106 on p. 35 was a secondary analysis. Appendix 6 gives response data. This check establishes the existence of an itemized list. It cannot certify every exclusion. Neither masked extraction in experiment 15 received this attachment. The original codes and reconciliation remain frozen.

## Reproduction and limits

The [plan commit](https://github.com/brando90/meta-review-cbt/commit/be0acdf0f0d1df7fe1a87ee13fdea54a84b44eee) followed observation of the conflicting text and preceded attachment retrieval. Run `python3 experiments/16_adhd_source_discrepancy_start_31Dec2026/check_source.py --download` from the repository root. It verifies three [file hashes](receipts.tsv), the two text passages, the figure identity, the three exclusion examples and the two Appendix 23 rows. We inspected the image visually. The script does not read its cells. All estimates and intervals are published values, with no new statistical test. Cost $0.00. [Companion](https://docs.google.com/document/d/1hAh87FjF-ZFVRwlvQUYx4bcy2Qj8Sc4Zn0KptOFiS6c/edit)
