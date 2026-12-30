# Honest Venue Readiness & Flagship-Review Assessment (12-29-2026)

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/review/HONEST_VENUE_READINESS_ASSESSMENT_12-29-2026.md>

**As of:** `12-29-2026` (Draft 4.5 Wave 2; post Experiments 09, 10 [pre-registered `2f77c53`], & 11, single-stage Light QA via `agy` `gemini-4-carbon-high` [`0C/5M/4m` all resolved in [`LIGHT_QA_DRAFT45_2026-12-29.md`](LIGHT_QA_DRAFT45_2026-12-29.md)], and deterministic `verify_numbers.py --self-test`)

**True Target Venues:** ***Clinical Psychology Review*** (Elsevier, primary target) and ***Perspectives on Psychological Science*** (APS/SAGE, conceptual test-case option) — **NOT ICML 2027**.

---

## Direct Answer to Brando's Honesty Prompt

> *"Honestly, what is the state of this project? Do you think it's ready to be submitted (given the results, knowing the manuscript might need more work) to ICML 2027 (or its true target venue)? Or to be an award paper? Be as honest as possible."*

1. **ICML 2027 Main Track (`0.5 / 10` — Wrong Discipline / Wrong Venue: DO NOT SUBMIT TO ICML):** This is a clinical psychology and cognitive-neuroscience critical review & meta-epidemiological reanalysis (`elsarticle`, APA synthesis), not a machine learning paper. Submitting to ICML 2027 would result in immediate desk rejection for out-of-scope subject matter.
2. **True Target Venues Today (*Clinical Psychology Review* & *Perspectives on Psychological Science*) — Substantially Stronger After Wave 2, Still `HOLD` Pending 3 Human/Editorial Gates:**

| Venue & Submission Option | Wave 1 (`12-28`, Draft 4.4) | Wave 2 (`12-29`, Draft 4.5 Today, As-Is 81p) | Projected Post-Trim / Post-Coauthor (`Option A` or `Option B`) | Award / Flagship Paper Probability |
|---|---:|---:|---:|---|
| ***Clinical Psychology Review*** (Option A: Single Paper) | `3.5–4.5 / 10` (`HOLD`) | **`5.2 / 10`** (`~20–30%` if sent at 81p without clinical co-author; high desk-return risk on length) | **`7.0–7.6 / 10`** (`~55–70%` send-out / revision path after applying Exp 11 `49p` trim + clinical co-author + remaining 13 paywalled PDFs/dual screen) | **NO (`~1–3%` best-review / flagship tier without prospective registered dual screen + randomized IPD)** |
| ***Perspectives on Psychological Science*** (Option B1: EF/ADHD Test Case) | `4.0–5.5 / 10` (`HOLD`) | **`6.2 / 10`** (`~30–40%` as full 10-reason draft) | **`7.5–8.0 / 10`** (`~60–75%` under Exp 11 Option B1 `~5,846`-word focal split + `175w` abstract + clinical co-author review) | **NO (`~2–5%`)** |
| ***Clinical Psychology Review*** (Option B2: Umbrella R2–R10 Split) | — | — | **`7.4–7.9 / 10`** (`39 <= 50` pages, `186w` abstract, once PROSPERO registered + dual-screened + 13 paywalled PDFs scored) | **Low (`~3–6%` after full dual-rater umbrella completion)** |

---

## What Wave 2 (`12-29-2026`, Draft 4.5) Decisively De-Risked

1. **Closed the R1–R10 Methodological Appraisal & Overlap Gap (Experiment 09):**
   - Wave 1 only appraised `10/24` reviews (`8/10` in R3, `0` in R4–R8, `0` ROBIS Phase 3 judgments, `0` computed CCA overlap matrices).
   - Wave 2 expands the audit to **`48` core & domain-anchor cited systematic reviews**, verifying open-access / PMC full texts for **`35 / 48` (`72.9%`) across `10 / 10` (`100%`) of `R1–R10`**, scoring single-rater preliminary **ROBIS Phase 3** (`17` Low, `13` Unclear, `5` High) alongside AMSTAR-2 (`7` High/Mod, `13` Low, `15` Critically Low), and computing exact **Pieper et al. (2014) Corrected Covered Area (CCA)** primary-study overlap (`19.33%` Very High [`34.98%` 2-way efficacy-vs-response] across open Depression CBT syntheses; `12.00%` High across Anxiety/Transdiagnostic syntheses).
2. **Closed the Equivalence, Confounding & Primary-RCT Sensitivity Gap Under Pre-Registration (Experiment 10, `PREREG.md` @ `2f77c53`):**
   - Directly answered Wave-1 QA's critique (*"nonsignificance is not equivalence, observational arms are imbalanced, and Exp 06 only copied summary points"*):
     - **Arm 10A (OSF Adult IPD `N = 1,401` / `n = 1,252`):** Proves `4/4` models are **TOST-equivalent within `|partial r| < 0.20`** (`p_TOST_Holm <= 1.04e-4`), shows within-iCBT planning rules out slopes `>= 0.10` outcome SDs (`90% CI [-0.009, +0.086]` SD) while bounding between-arm observational interactions at `0.171–0.215` SDs, eliminates baseline covariate imbalance via **Li–Morgan–Zaslavsky propensity-score overlap weighting** (`max |SMD| <= 7.0e-7`, `3/3` interactions null, `p_Holm = 1.000`), and rules out bottom-quartile (`<= P25`) severe-impairment moderation (`4/4` null, `p_Holm = 1.000`) and PIPS Two-Step engagement artifacts (`705/781` combined, `747/781` stay-rate).
     - **Arm 10B (`6` ODC-By-1.0 Metapsy Open RCT Databases, `394` unique Anxiety+Depression CBT trials + `271` unique CBT response trials across `7` disorders in the `8`-disorder database):** Enforcing strict one-estimate-per-study independence (`rho = 0.50`, REML+HKSJ), confirms waitlist inflation in anxiety (`+0.360 g [+0.141, +0.580], p_Holm = 0.0044`) and depression (`+0.353 g [+0.171, +0.534], p_Holm = 0.00064`), Low-RoB attenuation (`-0.212 g [-0.360, -0.064], p_Holm = 0.0104`), Low-RoB CBT vs. Behavioral Activation parity (`+0.077 g [-0.216, +0.370], p = 0.604`, `k = 120`), substantial surviving Low-RoB Non-Waitlist depression CBT efficacy (`g = 0.587 [0.415, 0.759]`, `k = 66`), and a **`40.0% [36.9%, 43.2%]`** (`k = 271` unique studies / `275` pairs, `4,819 / 12,271` vs. `1,614 / 9,846`) pooled 7-disorder trial response rate (`60.0%` non-response; `40.3%` in `k = 52` Low-RoB trials).
3. **Solved the 50-Page & Formatting Triage Problem Non-Destructively (Experiment 11 + `main.tex` Keywords Fix):**
   - Reduced `latex/main.tex` keywords from `10` to **`7` (`PASS: 1–7` CPR limit)** and built a deterministic, zero-orphan blueprint (`BLUEPRINT_50PAGE_CPR_AND_POPS_SPLIT_12-29-2026.md`) giving exact execution numbers for **Option A** (`49 <= 50`-page single *CPR* paper, `110` retained anchors, `5` Highlights `<= 78/85` chars) and **Option B** (`175w` *PoPS* EF/ADHD article + `39p`/`186w` *CPR* umbrella review).

---

## Remaining Human & Institutional Blockers Before Journal Submission

1. **`[p 10/10]` Clinical Psychologist Co-Author / Domain Review (Awaiting Invited Clinical-Psychology Collaborators Contacted `12-27-2026` — DO NOT RE-EMAIL):**
   - Already contacted `12-27-2026`. Top clinical psychology venues (*CPR* and *PoPS*) expect practicing/academic clinical-psychology co-authorship or verified domain sign-off alongside a computer-science first author.
2. **`[p 8/10]` Author Decision Between Option A (`49p` Single *CPR* Paper) and Option B (`PoPS` + `CPR` Two-Paper Split):**
   - Recommendation: **Option B (Two-Paper Split)** gives the highest expected publication value—submitting Paper B1 (*Executive Function, Stress, and Adult ADHD Test Case*, `~5,846` words, `175`-word abstract) rapidly to *Perspectives on Psychological Science* once clinical co-authors sign off, while registering `protocol_prisma_prior_draft.md` on PROSPERO/OSF and completing dual screening + the `13` paywalled PDFs via Stanford Library for Paper B2 (*CPR* `39`-page umbrella review). If keeping a single manuscript, execute Option A (`49 <= 50` pages).
3. **`[p 8/10]` Stanford Library Retrieval of Remaining `13/48` Paywalled/Stub Reviews + APA PsycINFO Export + Dual Independent Rating:**
   - Required to convert the `35/48` single-rater audit into a `48/48` (`100%`) dual-rated PRISMA/PRIOR umbrella review.
4. **`[p 7/10]` Restricted-Access Randomized Dismantling IPD Request (e.g., NIMH Data Archive / Metapsy IPD Consortium):**
   - Needed to test component-specific predictions `P1` and `P3` causally in randomized arms rather than observational cohorts.
