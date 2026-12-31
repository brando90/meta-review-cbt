# Duplicate source appraisal, 12-31-2026

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/15_duplicate_source_appraisal_start_31Dec2026/CKPT_exp15.md>

**TLDR:** As of 12-31-2026 both extractions cover the 39 accessible texts.

Created: 12-31-2026 01:26 CST
Last updated: 12-31-2026 01:59 CST

## Goal

Test the original six reviews against two fresh readings and show how every reason fares.

## What ran

Local Mac CPU, Python 3.11, no cluster jobs, no paid calls. Coordinator owns notices, builds and publication. Two Codex contexts own A.tsv and B.tsv. One editor prepared the separate brief. Account routed by coordinator. Usage reset unknown. The extraction had a 24-minute limit. Stanford Claude returned PASS WITH FIXES. We addressed the findings and ran deterministic checks. Overall 90-minute deadline at 02:54 CST.

## Results

39/48 texts paired, including two overviews. The forms agreed on 493/555 primary fields. Three of six original reviews retained credit for three of ten explanations. No sampling inference. See [results](results.md).

## Stuck / blocked

Nine sources lack a verifiable complete file. Clinical judgment remains open.

## Next steps

[p 8/10] Two independent human reviewers should complete the [empty forms](blank_appraisal.csv) before viewing the model ratings, so that agreement and clinical implications can be assessed independently. Reproduce the current counts with `python3 experiments/15_duplicate_source_appraisal_start_31Dec2026/appraise.py` at the repository root.

## Brando to-do

None during the run.

## Log

12-31-2026 01:27 CST -- Locked plan 73b852c after inspecting a68d4d9. Launch notice verified.
12-31-2026 01:28 CST -- Both extraction contexts started on identical source texts.
12-31-2026 01:30:59 CST -- Committed the source hashes at 2104d45 after readers started. Hashes unchanged through sealing.
12-31-2026 01:37 CST -- Both 39-row forms checked against the 39 sources and sealed.
12-31-2026 01:45 CST -- Compared sealed forms at c155600. Rebuilt the brief, journal paper, full draft and report.
12-31-2026 01:50 CST -- Published blank form at fce2fcf. The model review covers the changes through 13a1f7f.
12-31-2026 01:59 CST -- [Review and corrections](../../review/LIGHT_QA_DRAFT47_2026-12-31.md). All 39 source and packet hashes match. No active jobs.
