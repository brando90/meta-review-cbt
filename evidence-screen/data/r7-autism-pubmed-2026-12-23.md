# R7 targeted search: autism and ADHD slices in PubMed, 2026-12-23

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/evidence-screen/data/r7-autism-pubmed-2026-12-23.md>

**TLDR:** The pending PubMed leg of the R7 autism/ADHD search ran on 12-23-2026: A1 39, A2 49, A3 111, A4 39 hits. Every Europe PMC MED record from the 10-24 run appears in the PubMed results for all four slices; for A3 this was confirmed 65/65 with a supplementary full-idlist fetch (retmax=500, 111/111 ids) because the original idlist was truncated at 100 of 111. Counts are not directly comparable across the two databases because the query languages differ; no screening was done and the manuscript is unchanged.

Date: 12-23-2026.

## Why

`review/open_questions.md` item 7 and the [10-24 Europe PMC receipt](r7-autism-search-2026-10-24.md) ("Next" step 3) left the PubMed run of the same A1-A4 slices pending. This note records that run. It is a yield log, not a screen.

## Search (PubMed E-utilities, run 2026-12-23)

Script, raw responses and receipt: `search-runs/r7-autism-pubmed-2026-12-23/` (`q.py`, `receipt.json`, one esearch JSON per slice, `esummary_union.json` for the union of returned ids, plus the supplementary `q_a3_full.py` / `A3_full_idlist.json`). Endpoint: NCBI E-utilities `esearch.fcgi`/`esummary.fcgi`, `db=pubmed`, no credentials. Date ceiling `"2026/12/23"[dp]` (the run date), mirroring the 10-24 run's `FIRST_PDATE` ceiling.

| Slice | Question | PubMed hits 12-23 | idlist | Europe PMC hits 10-24 |
| --- | --- | --- | --- | --- |
| A1 | Autism + adult* + CBT + randomized | 39 | 39 | 4 |
| A2 | Autism + CBT + review/meta-analysis | 49 | 49 | 32 |
| A3 | Autism + CBT + moderator/predictor/IPD/treatment response | 111 | 100 of 111 (truncated; full 111 via supplementary fetch) | 70 |
| A4 | Adult ADHD + anxiety + CBT + moderator/predictor/comorbid | 39 | 39 | 22 |

Counts overlap and are not unique records. A3's original idlist is truncated at `retmax=100` of 111 hits; its `count` is the full hit count. A supplementary fetch (`q_a3_full.py`, raw response `A3_full_idlist.json`) retrieved the complete 111-id A3 idlist with the identical query to settle the overlap below.

## Translation notes (why the counts are not directly comparable)

- Europe PMC `TITLE_ABS` maps to PubMed `[tiab]`, `PUB_TYPE` to `[pt]`, and the `FIRST_PDATE` range to a `[dp]` range. A2 keeps title/abstract review terms only, as in the Europe PMC original.
- The 10-24 Europe PMC script used quoted truncations such as `TITLE_ABS:"randomi*"`, which Europe PMC does not expand (verified 12-23 by the probe below; the search README records the same for `"cognitive behavio*"`). The PubMed translation uses unquoted truncation (`randomi*[tiab]`), which PubMed expands. The two A1 queries are therefore not semantically identical.
- Empirical probe on 12-23 (`deep-research/search/wildcard_probe.py`, receipt `deep-research/search/wildcard-probe-2026-12-23.tsv`): `TITLE_ABS:"randomi*"` returned 14 hits vs 1,119,872 for unquoted `TITLE_ABS:randomi*`; `TITLE_ABS:"adverse effect*"` returned exactly the same count as `TITLE_ABS:"adverse effect"` (45,322), i.e. the wildcard inside quotes is ignored; `TITLE_ABS:"cognitive behavioral therap*"` alone returned 0 hits. So the 10-24 Europe PMC slices' quoted truncations contributed little or nothing — their hits came from unquoted disjuncts such as `TITLE_ABS:CBT` and `PUB_TYPE:"randomized controlled trial"` — a major reason the PubMed counts are higher. The R4-R10 script now spells out singular/plural variants instead of quoted wildcards (record: `../../review/LIGHT_QA_2026-12-23.md`).
- The run dates differ by two months (ceiling 2026-10-24 vs 2026-12-23) and the date fields differ (`FIRST_PDATE` vs `[dp]`). Only 2 of the 35 PubMed-only A1 records carry publication dates after 2026-10-24, so the later ceiling explains little of the A1 difference; indexing lag and field semantics do the rest.
- PubMed's own `querytranslation` (saved in each raw esearch JSON) shows no MeSH expansion beyond the tagged fields for these queries.

## Overlap with the 10-24 Europe PMC run

Comparing MED-source ids (Europe PMC `id` = PMID) against the PubMed results (A3 against the full 111-id list from the supplementary fetch):

| Slice | Europe PMC MED ids | In PubMed idlist | Europe PMC-only | PubMed-only |
| --- | --- | --- | --- | --- |
| A1 | 4 | 4 | 0 | 35 |
| A2 | 26 | 26 | 0 | 23 |
| A3 | 65 | 65 (full idlist; the original retmax=100 idlist showed 58) | 0 | 46 |
| A4 | 21 | 21 | 0 | 18 |

So the PubMed run contains every Europe PMC MED record for all four slices, plus additional records. For A3 the original retmax=100 idlist showed only 58 of 65 because 11 hits were truncated off; the supplementary full-idlist fetch (`q_a3_full.py`, `A3_full_idlist.json`) confirms all 65, leaving 46 PubMed-only A3 records. The additional A1 records include recent trials and protocols on CBT for autistic adults, for example PMID 42472472 (guided internet-delivered CBT for insomnia in autistic adults, 2026-11-10), PMID 43022349 (therapist-supported versus self-guided digital CBT for chronic pain with neurodevelopmental traits, 2026-12) and PMID 42093663 (exposure, extinction and cognitive appraisals in autistic adults with social anxiety, 2026-06). These are titles and metadata only, read from `esummary_union.json`; no abstract or full text has been read.

## What changes

- Nothing in the manuscript or bibliography. This is a count receipt, not screened evidence.
- The draft's wording that autism evidence is "thin rather than negative" and that no direct executive-function moderator test in autistic adults was found is unchanged: no title/abstract or full-text screening of the new PubMed hits has happened yet.
- The PubMed-only A1/A3 records are new triage candidates for the pending screen, alongside the three full-text candidates already listed on 10-24 (Ng-Cordell 2025, Roberts & Rankin 2025, Roisenberg 2026).

## Caveats

One database pair, one agent, counts at run time; no duplicate removal across slices; no screening, no second screener; PsycINFO/Ovid still pending (protocol 0.1 item). The PubMed counts are a supplementary yield log, not a replication of the Europe PMC counts.

## Next

1. Title/abstract triage of the PubMed-only A1 and A3 records against the inclusion criteria in `../protocol.md`, recorded like `d2-e1-screen-2026-10-25.md`.
2. Full texts of Ng-Cordell 2025, Roberts & Rankin 2025 and Roisenberg 2026, then verified-DOI citation decisions.
3. The PsycINFO/Ovid run of the same slices.
