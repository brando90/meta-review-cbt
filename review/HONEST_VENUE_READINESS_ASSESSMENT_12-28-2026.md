# Honest Venue Readiness & Flagship-Review Assessment (12-28-2026)

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/review/HONEST_VENUE_READINESS_ASSESSMENT_12-28-2026.md>  
**As of:** `12-28-2026` (Draft 4.4; post Experiments 07 & 08 and dual-family independent QA via `agy` `gemini-4-carbon-high` + opposite-family `personal-codex`)  
**True Target Venues:** *Clinical Psychology Review* (Elsevier, primary target) and *Perspectives on Psychological Science* (APS/SAGE, conceptual fallback) — **not ICML 2027**.

---

## Executive Verdict (Brutally Honest, Dual-Family QA Calibrated)

*Subjective editorial estimates for submission **today** (not empirically calibrated probabilities; post-revision outcomes remain uncertain and depend on peer review).*

| Venue | `agy` (`gemini-4-carbon-high`) Today | Opposite-Family `personal-codex` Today | Consensus Verdict Today | Award / Flagship Paper Today |
|---|---:|---:|---|---|
| ***Clinical Psychology Review*** (Elsevier) | **`4.5 / 10`** (`15–25%` accept) | **`3.5 / 10`** (`5–12%` accept) | **NO — HOLD (high desk-return risk)** | **NO (`< 0.5–3%`)** |
| ***Perspectives on Psychological Science*** (APS/SAGE) | **`5.5 / 10`** (`25–35%` accept) | **`4.0 / 10`** (`8–15%` accept) | **NO — HOLD (needs compression & clinical co-author)** | **NO (`< 1–4%`)** |

---

## What Is Genuinely Strong Today (Draft 4.4, Post Dual-QA Fixes)

1. **Disciplinary fairness & anti-confirmation-bias balance (strongest feature per both QA reviewers):** The paper does not cherry-pick anti-CBT claims. It preserves CBT's robust moderate average efficacy (`g = 0.56` vs. placebo; multiverse `g = 0.56`), separates pan-psychotherapy limits (dropout, relapse, therapist variance, harm under-reporting) from CBT-specific claims, integrates David H. Barlow's Unified Protocol (`barlow2014neuroticism`, `barlow2017up`, `sakiris2019up`, `carlucci2021up`, `southward2023upmodules`), and honestly reports nonsignificant secondary observational IPD moderation checks (Experiment 07) without overclaiming equivalence or randomized causation.
2. **Reproducible quantitative & visual backbone (Experiments 06, 07, 08):**
   - `23` DOI-verified meta-analytic benchmarks rendered in vector figures (`fig1_attenuation_and_components.pdf`, `fig2_failure_cascade.pdf`).
   - Reproducible secondary IPD reanalysis across two open observational adult cohorts (`N = 1,401` exported records; `n = 1,252` distinct participant records across 4 primary tests: 3 treatment-by-proxy interactions + 1 within-iCBT prognostic slope; all 4 nonsignificant after Holm correction, `p_Holm = 0.744–1.000`, residualized `abs(partial r) <= 0.052`; zero-CGT comparator sensitivity `n = 542`, `p = 0.580/0.848`; aggregate-only binned-mean `fig3_ipd_moderation.pdf` with zero individual coordinates).
   - Draft **PRISMA-P / PRIOR** umbrella protocol (`NOT YET REGISTERED`) + reproducible single-rater AMSTAR-2 critical-domain (`Yes / Partial_Yes / No`) and preliminary ROBIS domain (D1–D4) audit (`Table 1` in Section 2) across `10/24` full-text-verified reviews (`8/10` covering R3), strictly leaving `14/24` (`13` paywalled + `1` PMC stub) as *Pending Full Text*.
3. **Bibliographic and deterministic verification hygiene:** `485` BibTeX entries (`0` duplicate DOIs after consolidating `wettstein2026qol`), `294` unique cited keys, `0` undefined citations, `0` unresolved `\citegap` markers, `0` body overfull hboxes, consistent American English (`78` UK->US edits preserving verbatim quotes), `deep-research/sources/*.md` updated for all new entries, and `24/24` automated tests passing in `make test`.

---

## The 4 Real Editorial Blockers Preventing Submission Today

1. **Page-Budget & Formatting Overrun for *Clinical Psychology Review* (78 pages vs. ordinary 50-page limit — CRITICAL):**
   - In `elsarticle` `[preprint,12pt]`, `latex/main.pdf` is **78 pages**: **41 pages** of body text, tables, figures, and declarations (`~12,100` words across 17 sections) plus **37 pages** of references (starting on page 42; `294` cited keys).
   - *Clinical Psychology Review*'s Guide for Authors sets an ordinary **50-page limit** (exceptions require editorial justification), **1–7 keywords** (the manuscript currently has **10**), **unnumbered headings**, and separate **Highlights**. Without trimming ~130–150 redundant references and ~20% prose (or obtaining an explicit editorial length exception), CPR desk-return risk is very high.
2. **Not Yet a Completed Preregistered Dual-Screened Umbrella Review (CRITICAL for CPR):**
   - CPR favors preregistered (PROSPERO/OSF) systematic or umbrella reviews with **dual independent screening**, **APA PsycINFO/Ovid** coverage, **Corrected Covered Area (CCA)** primary-study overlap quantification, full **ROBIS Phase 3** judgments, and **100% full-text AMSTAR-2/ROBIS** appraisal across all ten reasons (`R1–R10`).
   - Today Experiment 08 is a single-rater preliminary audit of `10/24` retrieved full-text reviews heavily concentrated in R3 (`8/10` cover R3; `0/24` assigned R7/R8; `14/24` pending full text).
3. **Clinical Psychology Co-Author / Domain Verification Pending (HIGH):**
   - The author note candidly discloses that this is a theoretical critical review by a non-clinician. For a top clinical journal (`CPR` or `PoPS`), independent clinical-psychologist review/co-authorship (currently awaiting replies from invited clinical-psychology collaborators contacted `12-27-2026` — do not re-email) is essential.
4. **Empirical IPD Checks Are Observational & Narrower Than P1/P4 (HIGH — flagged by opposite-family QA):**
   - Experiment 07 uses two **observational** cohorts evaluating full CBT packages (`Donegan et al., 2025`, whose own script already checked baseline planning × treatment, and `Wettstein et al., 2026`), not randomized dismantling trials of cognitive restructuring vs. behavioral practice. Nonsignificance cannot establish statistical equivalence or directly test component-specific predictions P1 and P4.

---

## Concrete Next Steps (Ranked)

1. **`[p 10/10]` Collaborator clinical review (awaiting invited clinical-psychology collaborators contacted `12-27-2026`):** Incorporate clinical feedback and finalize co-authorship/acknowledgment roles.
2. **`[p 9/10]` Venue & length decision:** Choose between (a) trimming Draft 4.4 to `<= 50` pages (plus `<= 7` keywords, unnumbered headings, Highlights) for *Clinical Psychology Review*, or (b) compressing to a sharper ~8,500-word conceptual debate (`<= 200`-word abstract vs. current `213` rendered words) for *Perspectives on Psychological Science* (or splitting R1 out per Open Question 6).
3. **`[p 8/10]` Complete full-text retrieval & dual AMSTAR-2/ROBIS + PsycINFO + CCA overlap matrix:** Retrieve the `13` paywalled PDFs + `Vittengl2007Relapse` (`PMC2630051`) via Stanford library access, add R7/R8 systematic reviews, complete PRISMA-P registration on PROSPERO/OSF, and execute dual-rater appraisal including ROBIS Phase 3.
4. **`[p 7/10]` Restricted-access randomized IPD request (e.g., NIMH Data Archive / Metapsy IPD):** To move toward flagship empirical-review impact, request participant-level data from an existing randomized adult CBT dismantling trial with baseline executive-function measures to test P1/P3 causally.
