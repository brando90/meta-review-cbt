# Experiment 08: Draft PRISMA-P/PRIOR Umbrella Protocol & Preliminary AMSTAR-2/ROBIS Domain Audit (12-28-2026)

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/08_prisma_prior_protocol_and_amstar2_robis_audit_start_28Dec2026/README.md>

**TLDR:** Addresses Open Question 1 by delivering (1) a draft **PRISMA-P / PRIOR** umbrella-review protocol (`protocol_prisma_prior_draft.md`, explicitly marked `DRAFT — PENDING FULL PRISMA-P COMPLETION & PROSPERO / OSF PREREGISTRATION`) and (2) a reproducible, single-rater preliminary **AMSTAR-2** critical-domain (Shea et al., 2017; `Yes / Partial_Yes / No`) and **ROBIS** domain-summary (D1–D4; Whiting et al., 2016; prior to formal Phase 3) audit across **24 core cited meta-analyses** covering R1–R6 and R9–R10 (`0` assigned R7/R8; `data/core_meta_analyses_amstar2_robis.csv`, `scripts/audit_amstar2_robis.py`, `results/amstar2_robis_summary.json`, and `latex/tables/tab_amstar2_robis.tex`).

## Key Findings (Strict Full-Text Verification Policy)

- **Access stratification & domain coverage (`24` core meta-analyses):** `10/24` (`41.7%`, `8/10` covering R3) had full text retrieved and inspected via Europe PMC XML or PubMed Central HTML (`_build/exp08_cache/`); `14/24` (`58.3%` — `13` paywalled plus `1` PMC HTML stub, `Vittengl2007Relapse` `PMC2630051`) are strictly coded `UA` / `Pending Full Text` rather than guessing ratings from abstracts. This 24-review core subset covers R1–R6 and R9–R10 (`0` reviews assigned R7 or R8).
- **AMSTAR-2 Critical Domains among `10/10` full-text-verified reviews (`Partial_Yes` supported per Shea et al., 2017):**
  - **Protocol registration (Item 2):** `6/10` (`60.0%`) reported a registered/published protocol; `4/10` (`cuijpers2025unified`, `cuijpers2016update`, `cuijpers2019eysenck`, `driessen2015publicationbias`) did not report a review-specific protocol registration in the main text.
  - **Excluded-study list (Item 7):** Only `2/10` (`matsumoto2024components` online supp. app. 5–6; `pompoli2018dismantling` Online Supplement 4) explicitly cited a study-level excluded-study list; `8/10` reported PRISMA flow counts/flowcharts or included-study supplements only (`No_Counts_Only`).
  - **Primary-study RoB (Item 9):** `4/10` used full Cochrane RoB / RoB 2 (`Yes`), `5/10` used 4-criterion Cochrane RoB subsets omitting selective outcome reporting (`Partial_Yes`, not a critical flaw), and `1/10` (`leichsenring2022umbrella`) is an umbrella overview of 102 meta-analyses (`N_A_Umbrella` on primary-trial Items 9 & 15).
  - **Overall AMSTAR-2 critical-domain counts (main / strict):** `2/10` High/Moderate (`0` critical flaws; `1/10` strict requiring direct supplement archive verification), `4/10` Low (`1` critical flaw, including `1` umbrella overview; `5/10` strict), and `4/10` Critically Low (`>=2` critical flaws; `4/10` strict).
- **ROBIS Preliminary Domain Summary (D1–D4, prior to Phase 3):** `5/10` `Low`, `5/10` `Unclear` (`4` unregistered protocols rated `Unclear` on D1 + `leichsenring2022umbrella` on D4).

## Reproducibility

```bash
python3 experiments/08_prisma_prior_protocol_and_amstar2_robis_audit_start_28Dec2026/scripts/audit_amstar2_robis.py
python3 -m unittest experiments/08_prisma_prior_protocol_and_amstar2_robis_audit_start_28Dec2026/tests/test_amstar2_robis.py -v
```
