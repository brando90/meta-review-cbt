# Search yield log

`europepmc_counts.py` runs the review's ten search strings against Europe PMC and prints the hit count for each (title/abstract fields; review-type filter where marked). `counts-YYYY-MM-DD.tsv` holds the output of each run, including the exact query.

**What this is.** The yield of a reproducible search, the first step toward the PRISMA-style umbrella search listed in `review/open_questions.md`. No screening has been done on these hits.

**What this is not.** The roughly 300 sources in `sources/` were found by targeted search and reference-list chasing, not by screening these hit lists. The counts show how much literature sits behind each slice (for example 27 reviews on CBT for adult ADHD against 1,309 hits for anxiety CBT reviews), and where the argument's key question is nearly empty: 9 hits for ADHD + executive function + CBT + moderator/outcome, 42 for executive function as a moderator of psychotherapy outcome.

| Run | Note |
|---|---|
| 2026-10-21 | First run. Europe PMC treats `"cognitive behavio*"` as a literal phrase, so the first attempt returned zeros for the CBT/ADHD slices; the final strings spell out the four CBT variants. Counts change daily. |
| 2026-12-23 | R4-R10 slices (open question 9): twelve new strings in `europepmc_counts_r4_r10.py`, output `counts-r4-r10-2026-12-23.tsv` (R4a 276, R4b 582, R5 393, R6a 541, R6b 736, R7 1900, R8a 174, R8b 340, R9a 739, R9b 380, R10a 114, R10b 21). Yield logs only; not yet incorporated into `../protocol.md`. Counts corrected same day, before any commit, after light QA found quoted-wildcard terms Europe PMC does not expand plus an `inequalt*` typo (probe: `wildcard_probe.py` / `wildcard-probe-2026-12-23.tsv`; record: `../../review/LIGHT_QA_2026-12-23.md`); the first run's lower R6a/R6b/R8a/R8b/R9a/R10a values are superseded. |

**Next step.** See `../../review/open_questions.md` for the current queue: full texts of the D2/E1 and R7 candidates, a second screener, the PsycINFO run of the R7 slices, and incorporating the R4-R10 slices into `../protocol.md` if the umbrella search goes ahead (open question 1). The D2/E1 title/abstract screen was done on 10-25 (`../../evidence-screen/data/d2-e1-screen-2026-10-25.md`).
