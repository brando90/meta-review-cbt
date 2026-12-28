# Preregistration-Ready Umbrella Review Protocol (PRISMA-P & PRIOR Compliant)

**Status:** `DRAFT — PENDING FULL PRISMA-P COMPLETION & PROSPERO / OSF PREREGISTRATION (NOT YET REGISTERED)`  
**Date:** `12-28-2026`  
**Repository anchor:** `experiments/08_prisma_prior_protocol_and_amstar2_robis_audit_start_28Dec2026/protocol_prisma_prior_draft.md`  
**Reporting standards followed:** Preferred Reporting Items for Systematic Review and Meta-Analysis Protocols 2015 (**PRISMA-P**; Moher et al., 2015, `10.1186/2046-4053-4-1`) and Preferred Reporting Items for Overviews of Reviews of Healthcare Interventions (**PRIOR**; Gates et al., 2022, `10.1136/bmj-2022-070849`).

> **Important disclosure:** The current Draft 4.4 manuscript (`latex/main.pdf`) is a **critical theoretical review** with targeted reproducible search slices, not a completed systematic umbrella review. This protocol specifies the exact prospective design required to convert the synthesis into a preregistered, dual-screened umbrella review for *Clinical Psychology Review* (or a companion PROSPERO/OSF registration).

---

## 1. Administrative Information (PRISMA-P Items 1–5)

- **1a. Title:** Why, and for whom, does cognitive behavioral therapy (CBT) fail? Protocol for an umbrella review of systematic reviews and meta-analyses across ten failure explanations, with executive function and adult ADHD as a focal test case.
- **1b. Registration target:** PROSPERO (International Prospective Register of Systematic Reviews) and Open Science Framework (OSF) Registries — **to be submitted prospectively prior to dual-screener record selection**.
- **2. Authors & Roles:** Brando Miranda (corresponding author; Stanford University, `brando9@stanford.edu`); clinical co-author / independent second reviewer to be confirmed prior to registration lock.
- **3. Amendments:** Any post-registration deviation (e.g., eligibility refinement, search-date extension, or sensitivity subgroup addition) will be logged with date, rationale, and versioned diff in `protocol_amendments.md` and on PROSPERO/OSF.
- **4. Support / Funding:** None declared. No sponsor role in design, execution, or reporting.
- **5. Competing Interests:** None declared.

---

## 2. Rationale & Objectives (PRISMA-P Items 6–7; PRIOR Items 3–4)

### Rationale
Cognitive behavioral therapy (CBT) is the most widely studied psychological treatment and maintains moderate average effects against inactive comparators across major adult psychiatric disorders. Yet substantial proportions of patients drop out, fail to remit, relapse after acute response, or experience unmonitored adverse effects, and component-dismantling evidence leaves the specific causal contribution of explicit cognitive restructuring contested. Existing reviews examine isolated pieces of this picture (e.g., publication bias, dropout, relapse, alliance, therapist effects, adult ADHD, or specific disorder protocols) without grading all proposed failure explanations on a single, consistent evidence rubric or separating CBT-specific vulnerabilities from limitations shared across psychotherapies.

### Objectives (PICOS / Umbrella Framework)
1. **Primary objective:** Identify, appraise (via **AMSTAR-2** and **ROBIS**), and synthesize systematic reviews and meta-analyses evaluating ten prespecified failure explanations (**R1–R10**):
   - **R1:** Executive-function demands of cognitive restructuring and adult ADHD moderation/case study;
   - **R2:** Uncertain incremental contribution of the cognitive-restructuring component vs. behavioral/exposure components;
   - **R3:** Effect-size inflation from waitlist comparators, researcher allegiance, publication/reporting bias, and measurement heterogeneity;
   - **R4:** Non-response, non-remission, and premature dropout;
   - **R5:** Post-treatment relapse and recurrence;
   - **R6:** Deterioration, adverse events, and under-monitoring of harms;
   - **R7:** Patient-level clinical heterogeneity (comorbidity, trauma, neurodivergence, baseline severity);
   - **R8:** Contextual, socioeconomic, and structural barriers;
   - **R9:** Therapist effects, alliance, reactance, dose/format, and routine-care delivery gaps;
   - **R10:** Under-tested causal mechanisms of change (mediation, inhibitory learning, transdiagnostic emotional-avoidance models including Barlow's Unified Protocol).
2. **Focal case-study objective (R1 / P1–P4):** Evaluate whether baseline executive function or adult ADHD status moderates overall CBT response, specific cognitive-restructuring skill uptake, or treatment adherence, distinguishing randomized component/moderator evidence from observational cohorts.

---

## 3. Eligibility Criteria (PRISMA-P Item 8; PRIOR Item 5)

| Dimension | Inclusion Criteria | Exclusion Criteria |
|---|---|---|
| **Study design (Umbrella tier)** | Peer-reviewed systematic reviews, meta-analyses, network meta-analyses (NMAs), component NMAs (cNMAs), individual participant data meta-analyses (IPD-MAs), or umbrella reviews published in English. | Narrative commentaries without systematic search/synthesis, unpublished dissertations without peer review, study protocols without results (tracked separately for forward-citation follow-up). |
| **Focal case-study tier (R1/R7)** | For R1 (executive-function moderation of CBT) and R7 (adult ADHD/autism moderation), primary RCTs and prospective moderator cohorts are additionally eligible where no systematic review exists. | Cross-sectional non-treatment studies; pediatric-only samples unless explicitly labeled as indirect developmental context. |
| **Population** | Adults ($\ge 18$ years) with anxiety disorders, obsessive-compulsive disorder (OCD), post-traumatic stress disorder (PTSD), depressive disorders, transdiagnostic emotional disorders, or adult ADHD. | Non-human studies; purely medical/somatic rehabilitation trials without psychiatric or distress outcomes. |
| **Intervention** | Standard CBT, cognitive therapy (CT), internet-delivered CBT (iCBT), transdiagnostic CBT (including Barlow's Unified Protocol), or dismantled CBT components (cognitive restructuring, behavioral activation, exposure). | Interventions without a defined CBT/CT/behavioral-cognitive core (unless serving as active comparators). |
| **Comparators** | Waitlist/no-treatment, treatment-as-usual (TAU), pill/psychological placebo, pharmacotherapy, non-CBT bona fide psychotherapies, or dismantled CBT sub-packages. | Single-group uncontrolled pre–post summaries without comparator stratification (excluded from efficacy comparisons; allowed only for descriptive routine-care recovery/dropout benchmarks when explicitly labeled). |
| **Outcomes** | Standardized mean differences (Hedges' $g$ / Cohen's $d$), remission/response rates, premature dropout rates, relapse/recurrence rates, deterioration/adverse-event rates, harm-monitoring rates, alliance/therapist-effect variance, mediation/mechanism metrics, and baseline EF/ADHD moderation slopes/interactions. | Unvalidated ad hoc satisfaction scores without clinical, behavioral, or adherence endpoints. |

---

## 4. Information Sources & Search Strategy (PRISMA-P Items 9–10; PRIOR Item 6)

### Databases (5 planned sources)
1. **PubMed / MEDLINE** (via NCBI E-utilities API with immutable search receipts)
2. **Europe PMC** (full-text and citation indexing; baseline yield slices already logged in `deep-research/search/counts-2026-10-21.tsv` and `counts-r4-r10-2026-12-23.tsv`)
3. **APA PsycINFO (Ovid / EBSCO)** *(currently pending institutional export; mandatory before systematic completion)*
4. **Cochrane Database of Systematic Reviews (CDSR)**
5. **Epistemonikos** (dedicated systematic-review database for healthcare interventions) + backward/forward citation chasing of included umbrella reviews and clinical practice guidelines.

### Reproducible Baseline Search Architecture
- **R1–R3 & ADHD/EF slices:** 10 reproducible Europe PMC query strings archived in `deep-research/search/europepmc_counts.py` (`A1–A2`, `B1–B2`, `C1–C2`, `D1–D3`, `E1`).
- **R4–R10 slices:** 12 reproducible Europe PMC query strings archived in `deep-research/search/europepmc_counts_r4_r10.py` (`R4a–R10b`, unquoted truncation verified against Europe PMC syntax).
- **R7 neurodevelopmental supplementary slices:** 4 PubMed E-utilities strings archived in `evidence-screen/data/search-runs/r7-autism-pubmed-2026-12-23/q.py` (`A1–A4`).
- **Update rule:** All 5 databases will be re-run within 6 months of manuscript submission with date stamps, raw XML/RIS exports, and deduplication counts recorded in a PRISMA 2020 / PRIOR flow diagram.

---

## 5. Study Selection, Data Management & Overlap Control (PRISMA-P Items 11–13; PRIOR Items 7–10)

1. **Deduplication:** Deterministic DOI + PMID + normalized-title deduplication prior to screening.
2. **Dual Independent Screening:** Two independent reviewers (one methodological reviewer + one clinical psychology reviewer) will screen 100% of titles/abstracts and 100% of full texts against the eligibility table above. Inter-rater agreement will be reported using Cohen's $\kappa$ and percentage agreement; disagreements will be resolved by consensus or a third adjudicator.
3. **Excluded Full-Text Log:** Every review excluded at full-text review will be listed with its exact exclusion reason (satisfying AMSTAR-2 Item 7).
4. **Data Extraction:** Standardized, piloted extraction form capturing citation/DOI, protocol registration ID, databases & search end date, disorder scope, $k$ primary studies, $N$ participants, comparator class, statistical model (random-effects, NMA, IPD), pooled effect size with 95% CI/prediction interval, heterogeneity ($I^2$, $\tau^2$), primary-study RoB summary, publication-bias tests, and funding/COI disclosures. Dual extraction (or 100% independent verification of all numerical entries) will be enforced.
5. **Primary-Study Overlap Management (PRIOR Item 9):** Because CBT meta-analyses heavily overlap in primary RCTs (e.g., Cuijpers Metapsy depression database), **no cross-review pooled meta-analysis will be computed across overlapping reviews**. Primary-study overlap across reviews addressing the same domain will be quantified using the **Corrected Covered Area (CCA)** matrix (Pieper et al., 2014):
   $$\text{CCA} = \frac{N_{\text{occurrences}} - r}{r \cdot c - r}$$
   where $N_{\text{occurrences}}$ is total primary-study inclusions across reviews, $r$ is unique primary studies, and $c$ is the number of reviews ($0\text{--}5\%$ slight, $6\text{--}10\%$ moderate, $11\text{--}15\%$ high, $>15\%$ very high overlap). Where overlap is high/very high, the most recent, comprehensive, highest-AMSTAR-2 review will be designated the primary anchor while earlier or narrower reviews are retained for sensitivity comparisons.

---

## 6. Risk-of-Bias & Methodological Quality Appraisal (PRISMA-P Item 14; PRIOR Item 11)

Every included systematic review / meta-analysis will be appraised independently by two reviewers using **both**:
1. **AMSTAR-2** (Shea et al., 2017, *BMJ*, `10.1136/bmj.j4008`): all 16 items, with explicit tracking of the **7 critical domains**:
   - **Item 2:** Explicit a priori protocol registered/established before review conduct;
   - **Item 4:** Comprehensive literature search strategy (at least 2 databases, keywords/strategy reported, publication restrictions justified for *Partial Yes*, plus reference lists, trial registries, grey literature, expert consultation, and search within 24 months for *Yes*);
   - **Item 7:** List of excluded studies with justification;
   - **Item 9:** Satisfactory technique for assessing RoB in individual included studies (e.g., Cochrane RoB / RoB 2);
   - **Item 11:** Appropriate methods for statistical combination of results (random-effects, heterogeneity investigation);
   - **Item 13:** Accounting for RoB in individual studies when interpreting/discussing results;
   - **Item 15:** Adequate investigation of publication bias (small-study effects) and discussion of its likely impact.
   - **Overall Confidence Rating Rule (Shea et al., 2017):**
     - *High:* 0 or 1 non-critical weakness;
     - *Moderate:* >1 non-critical weakness, 0 critical flaws;
     - *Low:* 1 critical flaw (with or without non-critical weaknesses);
     - *Critically Low:* >1 critical flaw (with or without non-critical weaknesses).
2. **ROBIS** (Whiting et al., 2016, *J Clin Epidemiol*, `10.1016/j.jclinepi.2015.06.005`): 4 domains (**D1** study eligibility criteria; **D2** identification & selection of studies; **D3** data collection & study appraisal; **D4** synthesis & findings) plus overall risk-of-bias judgment (`Low`, `High`, `Unclear`).
3. **Full-Text Verification Rule:** No AMSTAR-2 or ROBIS domain will be scored as `Yes`/`Low` from an abstract alone; any review whose full text is inaccessible at preliminary audit is labeled `Unable to Assess (Paywalled — Abstract Only)` until full-text retrieval is completed.

---

## 7. Synthesis, Evidence Grading & Sensitivity Plan (PRISMA-P Items 15–17; PRIOR Items 12–16)

- **Structured synthesis by R1–R10:** Tabulated and visualized by comparator type (waitlist/inactive vs. pill/psychological placebo vs. TAU vs. active psychotherapy/pharmacotherapy) and methodological quality stratum (all trials vs. low-RoB trials vs. bias-adjusted estimates).
- **Sensitivity analyses:** (a) Restricting conclusions to reviews rated `High` or `Moderate` on AMSTAR-2 and `Low` risk of bias on ROBIS; (b) Separating CBT-specific failure mechanisms from pan-psychotherapy baseline rates (dropout, relapse, alliance, therapist variance); (c) Separating depression-derived evidence from anxiety-disorder and adult-ADHD evidence.
- **Outcome Prioritization & Meta-Bias Assessment:** Primary outcomes per domain are (a) post-treatment target-symptom Hedges' $g$ stratified by comparator class (waitlist vs. placebo/TAU vs. active therapy), (b) remission and premature-dropout proportions, (c) $\ge 1$-year relapse rates, and (d) harm-monitoring and deterioration proportions; secondary outcomes are quality of life, functional impairment, and baseline moderator slopes. Meta-bias across reviews will be evaluated via AMSTAR-2 Item 15, ROBIS Domain 4, and reporting of small-study/publication-bias adjustments (funnel plots, Egger tests, trim-and-fill, selection models, or unpublished-trial registries).
- **Certainty / Claim Grading:** Each of the ten reasons (`R1–R10`) is assigned an explicit verdict matching the four-level rubric in `review/claim_evidence_map.md` and `latex/sections/03-taxonomy.tex` (`supported`, `partly supported`, `contested`, `open`), mapped 1-to-1 to verified source passages.
- **Dissemination & Open Science:** Full search receipts, extraction sheets, AMSTAR-2/ROBIS CSV tables, and verification scripts will be deposited publicly in `https://github.com/brando90/meta-review-cbt` and OSF upon registration.
