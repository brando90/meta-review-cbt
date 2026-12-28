# meta-review-cbt

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/README.md>

**TLDR:** Draft 4.4 (`12-28-2026`) advances the ten-reason critical review of why cognitive behavioral therapy (CBT) may fail (with executive function and adult attention-deficit/hyperactivity disorder [ADHD] as the deepest test case) by adding: (1) reproducible secondary Individual Participant Data (IPD) analyses across two open observational adult cohorts (`N = 1,401` exported records; `n = 1,252` distinct records across four primary models—three treatment-by-proxy interactions and one within-iCBT prognostic slope—all nonsignificant after Holm correction, `p_Holm = 0.744–1.000`, residualized `abs(partial r) <= 0.052`; Exp 07, Fig. 2), (2) a draft PRISMA-P/PRIOR umbrella protocol (`NOT YET REGISTERED`) plus a reproducible single-rater preliminary AMSTAR-2 critical-domain and ROBIS domain (D1–D4) audit across 24 core meta-analyses covering R1–R6 and R9–R10 (`10/24` full-text verified, `14/24` pending full text; Exp 08, Table 1), (3) David H. Barlow's Unified Protocol & transdiagnostic emotional-avoidance synthesis in Section 15 (R10), (4) American English standardization across `latex/sections/` (`78` UK->US edits preserving verbatim quotes), and (5) a dual-family QA-calibrated *Clinical Psychology Review* / *Perspectives on Psychological Science* readiness and 50-page budget audit (`78` pages today vs. CPR's ordinary `50`-page guideline). **Not ready for journal submission today** (dual-family QA consensus: `HOLD`).

**Key Artifacts:** [Draft 4.4 PDF](latex/main.pdf) · [Honest Venue Readiness Assessment (12-28-2026)](review/HONEST_VENUE_READINESS_ASSESSMENT_12-28-2026.md) · [Claim–Evidence Map](review/claim_evidence_map.md) · [Venue & 50-Page Budget Notes](review/venue.md) · [Experiment Log](experiments/LOG.md) · [Verification Log](deep-research/VERIFICATION.md)

> *Why Does CBT Fail? A Critical Review of Ten Proposed Explanations, with Executive Function and Adult ADHD as a Test Case*

---

## Ranked Experiment-Impact Guide (Sorted Highest-to-Lowest Paper Impact for Vacation Triage)

Target venues: ***Clinical Psychology Review*** (primary) and ***Perspectives on Psychological Science*** (conceptual fallback) — *not ICML 2027*. Every workstream below is ranked by marginal impact on editorial acceptance and reviewer resilience.

| Rank | Tier | Experiment / Workstream | Paper Placement | Impact Rationale (1–2 sentences) |
|---:|---|---|---|---|
| **1** | **Tier 1 (Core)** | [`07_open_ipd_ef_adhd_moderation_test_start_28Dec2026`](experiments/07_open_ipd_ef_adhd_moderation_test_start_28Dec2026/README.md) | **Main Body (Sec. 11, Fig. 2; Sec. 17)** | Reanalyzes `N = 1,401` adult records (`n = 1,252` distinct across 4 primary tests: 3 treatment-by-proxy interactions + 1 within-iCBT prognostic slope) across two open observational cohorts (`Donegan et al., 2025` PIPS `N=781`; `Wettstein et al., 2026` adult ADHD `N=620`): all 4 primary tests are nonsignificant after Holm correction (`p_Holm = 0.744–1.000`, `abs(partial r) <= 0.052`), corroborating Donegan et al.'s null check without establishing equivalence or directly testing randomized component-specific predictions P1/P4. |
| **2** | **Tier 1 (Core)** | [`08_prisma_prior_protocol_and_amstar2_robis_audit_start_28Dec2026`](experiments/08_prisma_prior_protocol_and_amstar2_robis_audit_start_28Dec2026/README.md) | **Main Body (Sec. 2, Table 1; Sec. 17) + Supplement Protocol** | Supplies a draft PRISMA-P/PRIOR umbrella protocol (`NOT YET REGISTERED`) and a reproducible single-rater AMSTAR-2 critical-domain (`Yes/Partial_Yes/No`) & preliminary ROBIS (D1–D4) audit over `10/24` OA/PMC core meta-analyses (`8/10` covering R3; `13` paywalled + `1` PMC stub strictly marked Pending Full Text; `0` assigned R7/R8). |
| **3** | **Tier 1 (Core)** | [`06_quantitative_attenuation_and_failure_audit_start_27Dec2026`](experiments/06_quantitative_attenuation_and_failure_audit_start_27Dec2026/README.md) | **Main Body (Sec. 7 Fig. 1; Sec. 12 Fig. 3)** | Anchors the paper's visual thesis with 23 DOI-verified published meta-analytic benchmarks showing comparator/bias attenuation (`g = 0.94 -> 0.22`) alongside patient-level dropout, non-remission, relapse, deterioration, and harm-monitoring rates without falsely pooling overlapping reviews. |
| **4** | **Tier 2 (High)** | [`05_r7_pubmed_screen_and_candidate_integration_start_27Dec2026`](experiments/05_r7_pubmed_screen_and_candidate_integration_start_27Dec2026/README.md) | **Main Body (Secs. 2, 10, 11, 13)** | Screens all 93 unique PubMed-only R7 records (`A1/A3/A4`), settles the `Matsumoto/Hamatani 2024` adult-ADHD cNMA (`43` RCTs, `N = 3,817`) and `Kuroda 2022` autism follow-ups, integrates 13 Crossref-verified references, and confirms `0` randomized adult ADHD/EF anxiety-moderation trials in those slices. |
| **5** | **Tier 2 (High)** | [`03_clinical_goals_engagement_and_timing`](experiments/03_clinical_goals_engagement_and_timing/changes_clinical_perspective.md) | **Main Body (Secs. 13, 14, 15, 17)** | Integrates practicing-clinician perspectives on acceptance, alliance, reactance, structured feedback, timing, and top-down vs. strategic restructuring while rigorously separating published evidence from clearly labeled clinical opinion. |
| **6** | **Tier 2 (High)** | [`02_cbt_are_the_reviewers_so_of_course_it_has_the_most_evidence_most_accepted`](experiments/02_cbt_are_the_reviewers_so_of_course_it_has_the_most_evidence_most_accepted/changes_cbt_reviewer_bias.md) | **Main Body (Sec. 7.3)** | Disciplines the researcher-allegiance and publication-bias section: retains verified allegiance/file-drawer evidence (`Munder 2013`, `Driessen 2015`) while explicitly rejecting unsupported claims of CBT-specific peer-reviewer suppression. |
| **7** | **Tier 3 (Supporting)** | [`01_1st_principles_evolutionary_argument_against_cbt`](experiments/01_1st_principles_evolutionary_argument_against_cbt/changes_to_paper_based_on_my_evolutionary_argument.md) | **Main Body (Sec. 15.1) + Repo Verification Harness** | Refines the evolutionary-learning argument into a defensible behavioral-practice hypothesis with cognitive counterevidence (`Doll 2009`, `Li 2011`) and hosts the core automated citation/receipt verification suite (`check_revision.py`). |
| **8** | **Tier 3 (Audit Trail)** | [`evidence-screen/`](evidence-screen/protocol.md) | **Companion Audit Trail (Not a Second Manuscript)** | Preserves the original Protocol 0.2, 10 Europe PMC receipts, 21-record executive-function screen, imported blog/Google-Doc provenance, and 6 unit tests verifying search-script integrity. |
| **9** | **Tier 4 (Archive)** | [`04_cbt_limits_outline_personal_communication_start_25Oct2026`](experiments/04_cbt_limits_outline_personal_communication_start_25Oct2026/README.md) & [`00_including_andreas_emails`](experiments/00_including_andreas_emails/change_to_paper_based_on_her_view.md) | **Historical Provenance Only (Keep Out of Manuscript)** | Archives early October–November 2026 planning notes and collaborator-outline triage on `main` with all private correspondence and personal health details stripped. |

---

## Scope and Core Conclusions

The review grades ten proposed reasons CBT may fail (R1–R10): executive demands (R1), uncertain cognitive-component contributions (R2), biased/comparator-sensitive effect estimates (R3), non-response and dropout (R4), relapse (R5), under-recorded harms (R6), patient heterogeneity (R7), context/access (R8), therapist/delivery factors (R9), and under-tested mechanisms including Barlow's transdiagnostic Unified Protocol (R10).

1. CBT works on average (`g = 0.56` vs. placebo; multiverse `g = 0.56`), while non-remission (`49.0%` across 100 anxiety articles; `59.7%` IAPT non-recovery), dropout (`15.9%` pre / `26.2%` during), relapse (`29%` at 1y, `54%` at 2y in depression), and delivery/access gaps remain substantial; most of these limits are shared across psychotherapies.
2. Package efficacy does not identify a causal component. Component findings are mixed, often underpowered, and sensitive to disorder, comparator, and follow-up; even within Barlow's Unified Protocol, transdiagnostic delivery matches single-disorder CBT with higher odds of completion (`OR = 3.11`) without yet establishing module-specific mechanistic mediation (`Southward et al., 2023`).
3. Strong claims that low executive function or ADHD makes full-package CBT globally fail are **not supported** by existing moderator studies. Across two open observational adult cohorts (`Donegan et al., 2025`; `Wettstein et al., 2026`), three treatment-by-proxy interactions and one within-treatment prognostic slope were nonsignificant after Holm correction; these observational checks do not establish statistical equivalence and do not directly test the randomized component-specific predictions (`P1–P5`).
4. Researcher allegiance and publication selection warrant scrutiny, without establishing CBT-specific reviewer suppression.
5. Current methodology is a critical theoretical review with targeted reproducible screens and a preliminary single-rater AMSTAR-2/ROBIS domain audit (`10/24` retrieved full-text core reviews, `8/10` covering R3); completing full PRISMA-P/PRIOR registration, PsycINFO/Ovid export, dual independent screening, full-text appraisal of the remaining 14 reviews, clinical co-author review, and a venue/length decision (`78` pages today vs. CPR's ordinary `50`-page guideline) are the main gates before submission.

The [current blog post](https://github.com/brando90/brandomiranda/blob/55b7edf3c920e658998e41fd6b8408acd054a6c9/_posts/2026-11-08-why-cbt-doesnt-make-sense-to-me.md) is a separate, independently maintained artifact. The [original imported blog draft](evidence-screen/sources/blog-original.md) remains unchanged.

---

## Repository Map

| Folder | Role |
|---|---|
| `latex/` | Canonical Draft 4.4 manuscript (`main.tex`, 18 section files, 3 aggregate vector PDF figures, 1 generated AMSTAR-2/ROBIS table, and committed `main.pdf`; `elsarticle` format, standardized American English). |
| `deep-research/` | Search protocol, topic notes (`sources/`), canonical Crossref-verified bibliography (`485` entries, `294` unique cited keys), and verification logs. |
| `experiments/` | Numbered workstreams (`00`–`08`) on `main`: reproducible observational IPD reanalysis (Exp 07), draft PRISMA-P/PRIOR protocol & preliminary AMSTAR-2/ROBIS audit (Exp 08), benchmark figures (Exp 06), R7 PubMed screening (Exp 05), and earlier revision plans (`00`–`04`). |
| `review/` | Dual-QA-calibrated venue readiness assessment (`HONEST_VENUE_READINESS_ASSESSMENT_12-28-2026.md`), venue & 50-page budget notes, claim–evidence map, open questions, QA logs, and changelog. |
| `evidence-screen/` | Companion audit trail for the ADHD/EF case study (Protocol 0.2, 10 Europe PMC receipts, 21-record screen, tests); **not a second submission manuscript**. |
| `AGENTS.md`, `CLAUDE.md` | Shared project instructions for coding agents. |

---

## Build and Check

From the repository root:

```bash
make paper   # Build latex/main.pdf (Draft 4.4).
make screen  # Build the evidence-screen companion PDF.
make test    # Run all 24 tests (6 companion + 7 verification + revision consistency + Exps 06, 07, 08).
```

Copyrighted reading copies and raw downloaded OSF/PMC caches remain in gitignored `_build/` directories. Zero individual participant rows or individual scatter coordinates are tracked in this repository (Experiment 07 Figure 2 plots aggregate quantile-binned means $\pm 1$ SE with minimum $n \ge 8$ per bin).

## Ground Rules

- Commit and push directly to `main`, preserving concurrent work (`git pull --rebase`, never force-push). Work lives in `experiments/NN_<setup_name>_start_<DDMonYYYY>/`, never in long-lived branches.
- Resolve every DOI through Crossref and inspect abstracts or full-text passages before quoting numbers. Never fabricate AMSTAR-2/ROBIS scores from paywalled abstracts.
- This is a theoretical critical review with secondary open-data checks by a non-clinician, not medical advice. No journal submission has been made.
