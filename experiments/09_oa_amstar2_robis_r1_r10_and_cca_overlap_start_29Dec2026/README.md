# Experiment 09: Expanded Open-Access AMSTAR-2 & ROBIS (Phase 3) Audit Across R1–R10 + Primary-Study CCA Overlap (12-29-2026)

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/09_oa_amstar2_robis_r1_r10_and_cca_overlap_start_29Dec2026/README.md>

**TLDR:** Expands Wave 1's preliminary `10/24` appraisal (`8/10` in R3, `0` in R4–R8) to **48 core and domain-anchor cited systematic reviews and meta-analyses**, verifying open-access / PubMed Central full texts for **`35 / 48` (`72.9%`)** across **all ten failure explanations (`R1–R10`, `10/10 = 100%` covered)** while strictly preserving `13 / 48` (`12` paywalled + `1` PDF-only PMC deposit `Vittengl2007Relapse`) as *Pending Full Text*, adding single-rater preliminary **ROBIS Phase 3** overall risk-of-bias judgments, and computing exact **Corrected Covered Area (CCA; Pieper et al., 2014)** primary-study overlap matrices across open Depression (`CCA = 19.33%`, Very High) and Anxiety/Transdiagnostic (`CCA = 12.00%`, High) CBT trial corpora.

---

## Key Verified Findings (`35 / 48` Full-Text Reviews; `10 / 10` Reasons `R1–R10`)

- **Reason coverage (`35` full-text-verified reviews):** `R1` (`5`), `R2` (`4`), `R3` (`8`), `R4` (`3`), `R5` (`3`), `R6` (`1`), `R7` (`4`), `R8` (`3`), `R9` (`7`, including `johns2019therapist` upgraded from Wave-1 pending via White Rose author manuscript), `R10` (`3`).
- **AMSTAR-2 Critical Domains (Shea et al., 2017; `Yes / Partial_Yes / No_MA / N_A_Umbrella / No`):**
  - **Protocol registration (Item 2):** `20 / 35` (`57.1%`) reported an a priori registered/published protocol (`PROSPERO`, `OSF`, `Cochrane`, or `BMJ Open`); `15 / 35` (`42.9%`) did not (including `hoskins2026anxiety`, whose OSF link hosted post-publication R code rather than a prospective protocol).
  - **Literature search (Item 4):** `34 / 35` (`97.1%`) met `Yes` or `Partial_Yes` ($\ge 2$ databases); `1 / 35` (`carlbring2018icbt`) searched only a single electronic database (`PubMed`) and excluded unpublished English studies (`No`).
  - **Excluded-study list (Item 7):** Only `8 / 35` (`22.9%`) cited or published a study-level excluded-study list (`4 / 35 = 11.4%` directly inside the main PDF/XML; `4 / 35` citing a named online supplement), while `27 / 35` (`77.1%`) provided aggregate PRISMA flow counts only.
  - **Overall AMSTAR-2 critical-domain ratings (main / strict):** `7 / 35` (`20.0%`, incl. `1` umbrella overview; `4 / 35 = 11.4%` strict) **High/Moderate** (`0` critical flaws), `13 / 35` (`37.1%`, incl. `1` umbrella overview; `15 / 35 = 42.9%` strict) **Low** (`1` critical flaw), and `15 / 35` (`42.9%`; `16 / 35 = 45.7%` strict) **Critically Low** ($\ge 2$ critical flaws).
- **ROBIS Domains D1–D4 & Preliminary Phase 3 Overall Risk of Bias (Whiting et al., 2016):**
  - `17 / 35` (`48.6%`) **Low**, `13 / 35` (`37.1%`) **Unclear**, and `5 / 35` (`14.3%`) **High** (`hoskins2026anxiety`, `carlbring2018icbt`, `wakefield2021iapt`, `truijens2019manual`, `stockton2019mediation`).
- **Primary-Study Overlap (`Corrected Covered Area`, Pieper et al., 2014):**
  - Across `3` open Depression CBT syntheses (`Metapsy Depression CBT Efficacy`, `Metapsy Depression CBT Response`, and `Ebert et al., 2016` Table 1 iCBT deterioration RCTs), **`CCA = 19.33%` (Very High `> 15%`)** (`34.98%` 2-way overlap between efficacy and response corpora).
  - Across `6` open Anxiety/Transdiagnostic CBT syntheses (`GAD`, `Panic`, `SAD`, `Transdiagnostic`, `Anxiety Response`, and `Ougrin, 2011` Tables 1–4), **`CCA = 12.00%` (High `11–15%`)**, empirically validating our rule against pooling summary point estimates across overlapping CBT meta-analyses.

## Reproducibility

```bash
python3 experiments/09_oa_amstar2_robis_r1_r10_and_cca_overlap_start_29Dec2026/scripts/audit_expanded_amstar2_robis_cca.py
python3 -m unittest experiments/09_oa_amstar2_robis_r1_r10_and_cca_overlap_start_29Dec2026/tests/test_exp09_amstar2_robis_cca.py -v
```
