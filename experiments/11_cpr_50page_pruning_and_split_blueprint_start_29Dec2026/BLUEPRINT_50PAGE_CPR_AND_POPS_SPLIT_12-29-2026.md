# Deterministic 50-Page *Clinical Psychology Review* Pruning & Two-Paper Split Blueprint (12-29-2026)

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/11_cpr_50page_pruning_and_split_blueprint_start_29Dec2026/BLUEPRINT_50PAGE_CPR_AND_POPS_SPLIT_12-29-2026.md>

**TLDR:** Resolves Draft 4.5's length and formatting blocker (`81` rendered pages vs. *Clinical Psychology Review*'s ordinary `50`-page limit) via two reproducible, non-destructive execution blueprints: **Option A** trims prose by `26.8%` (`12,641 -> 9,255` stripped words) and consolidates `187` single-mention secondary citations while preserving `110` primary meta-analytic/empirical anchors (`0` orphaned multi-cite brackets), landing at **`49` projected pages (`<= 50`)**; **Option B** (Open Question 6) splits the manuscript into a focal **`~5,846`-word *Perspectives on Psychological Science* test-case paper** (`175`-word abstract `<= 200`) and a **`39`-page *Clinical Psychology Review* umbrella review** (`186`-word abstract `<= 250`).

---

## 1. Live Manuscript Baseline Audit

- **Compiled PDF (`latex/main.pdf`):** `81` pages (`44` body/table/figure/declaration pages + `37` bibliography pages starting on p. `45`).
- **Keywords (`latex/main.tex`):** `7` keywords (`PASS: 1-7 compliant`).
- **Bibliography density (`elsarticle-harv`, 12pt `preprint`):** `297` unique cited keys across `37` pages = **`8.03` references/page** (`~12.6%` of a page per reference).

---

## 2. Option A — Single-Paper *Clinical Psychology Review* (`<= 50` Pages) Execution Spec

1. **Citation consolidation (`297 -> 110` keys = `37 -> 14` bibliography pages):**
   - Retains `100%` of empirical table/figure/benchmark/AMSTAR-2/ROBIS/TOST/Metapsy anchors, `100%` of narrative `\citet{}` citations, `100%` of multi-section references, and `>= 1` anchor inside every multi-key `\citep{}` bracket (`0` orphaned multi-key brackets).
   - Consolidates `187` single-section illustrative secondary citations (`170` single-key parenthetical occurrences folded simultaneously during section-level prose tightening; listed exhaustively in `results/pruning_split_metrics.json`).
2. **Section-by-section prose tightening (`12,641 -> 9,255` words = `44 -> 35` body pages; total `35 + 14 = 49 <= 50` pages):**

| Section File | Section Title | Current Words | Unique Cites | Option A Target Words | Delta | Option B Split Route |
|---|---|---:|---:|---:|---:|---|
| `00-abstract.tex` | Abstract | `212` | `0` | `215` | `+3` | Both (tailored) |
| `01-introduction.tex` | 1. Introduction | `654` | `6` | `480` | `-174` | Both (tailored) |
| `02-method.tex` | 2. Method & AMSTAR-2/ROBIS Audit | `912` | `41` | `620` | `-292` | B2 (CPR Umbrella) |
| `03-taxonomy.tex` | 3. Map of Ten Reasons (R1-R10) | `238` | `2` | `380` | `+142` | B2 (CPR Umbrella) |
| `04-demands.tex` | 4. Executive Demands of Restructuring | `265` | `8` | `220` | `-45` | B1 (PoPS EF/ADHD) |
| `05-stress.tex` | 5. Stress & Prefrontal Executive System | `464` | `21` | `360` | `-104` | B1 (PoPS EF/ADHD) |
| `06-adhd.tex` | 6. Executive Function in ADHD | `215` | `4` | `180` | `-35` | B1 (PoPS EF/ADHD) |
| `07-evidence.tex` | 7. Efficacy, Waitlist & RoB Attenuation | `1007` | `18` | `620` | `-387` | B2 (CPR Umbrella) |
| `08-ingredients.tex` | 8. Active Ingredients & Dismantling | `684` | `22` | `540` | `-144` | Both (B1 detail / B2 summary) |
| `09-alternatives.tex` | 9. Alternatives & ADHD Medication | `478` | `12` | `340` | `-138` | B1 (PoPS EF/ADHD) |
| `10-adhd-cbt.tex` | 10. CBT in Adult ADHD | `646` | `26` | `500` | `-146` | B1 (PoPS EF/ADHD) |
| `11-moderators.tex` | 11. EF/ADHD Moderation & Open IPD TOST | `1084` | `19` | `780` | `-304` | B1 (PoPS EF/ADHD) |
| `12-nonresponse.tex` | 12. Non-Response, Dropout, Relapse & Harm | `750` | `37` | `560` | `-190` | B2 (CPR Umbrella) |
| `13-patients.tex` | 13. Patient, Neurodivergent & Context Factors | `1111` | `42` | `800` | `-311` | B2 (CPR Umbrella) |
| `14-delivery.tex` | 14. Therapist, Delivery & Routine Care | `865` | `41` | `640` | `-225` | B2 (CPR Umbrella) |
| `15-mechanism.tex` | 15. Theory, Unified Protocol & Measurement | `2030` | `58` | `1220` | `-810` | B2 (CPR Umbrella; §15.1 to B1) |
| `16-objections.tex` | 16. Strongest Objections | `363` | `2` | `300` | `-63` | B1 (PoPS EF/ADHD) |
| `17-agenda.tex` | 17. Predictions (P1-P5) & Conclusion | `663` | `0` | `500` | `-163` | Both (P1-P5 in B1; Umbrella in B2) |

3. **Ready-to-Paste Elsevier *Clinical Psychology Review* Highlights (`<= 85` characters incl. spaces verified):**

- `Grades ten reasons CBT fails against meta-analytic and open-trial evidence.` (`75/85` chars)
- `Waitlist controls and trial risk of bias inflate CBT efficacy by 0.21-0.36 g.` (`77/85` chars)
- `About 60% of RCT CBT patients do not respond; dropout and relapse match peers.` (`78/85` chars)
- `Adult IPD TOST rules out moderate (|r|>=0.20) EF or ADHD moderation of CBT.` (`75/85` chars)
- `Separates pan-therapy limits from untested component-specific CBT hypotheses.` (`77/85` chars)

4. **Unnumbered Headings Conversion (CPR Author Guide):**
   - At final CPR submission, add `\setcounter{secnumdepth}{0}` in `latex/main.tex` after `\journal{Clinical Psychology Review}` and replace `Section~\ref{...}` cross-references with named section phrases (e.g., *in the Method section*).

---

## 3. Option B — Two-Paper Split Spec (Open Question 6: *PoPS* + *CPR*)

### Paper B1: *Perspectives on Psychological Science* (`~5,846` words, `169` refs, `175`-word abstract `<= 200`)
- **Working title:** *When Does Cognitive Restructuring Ask Too Much? Executive Function, Acute Stress, and Adult ADHD as a Test Case for Cognitive Behavioral Therapy*
- **Included sections & figures:** Sections `1, 4, 5, 6, 8, 9, 10, 11, 15.1 (evolutionary learning), 16, 17 (P1-P5)` + `Fig. 1B`, `Fig. 2` (Exp 07 observational IPD), and `Fig. 3A` (Exp 10A TOST equivalence bounds).
- **Ready-to-paste `<= 200`-word abstract (`175` words):**
  > Cognitive restructuring asks an anxious patient to hold an automatic thought in working memory, inhibit its emotional pull, weigh counterevidence, and shift perspective—capacities taxed by acute arousal and often reduced in adult attention-deficit/hyperactivity disorder (ADHD). Popular accounts conclude that anxiety takes the prefrontal cortex offline and makes cognitive behavioral therapy (CBT) fail. Grading this claim against laboratory neuroscience, component trials, and secondary individual participant data (IPD) yields a narrower verdict. Working-memory load impairs laboratory reappraisal, yet human acute-stress studies rarely abolish it, and dismantling trials leave the incremental benefit of explicit restructuring contested across disorders. Across two open adult observational cohorts (N = 1,401 records; n = 1,252 analyzed), equivalence tests rule out moderate baseline executive-planning or ADHD-productivity moderation of full-package CBT (|partial r| < 0.20, p_Holm <= .0001), including after propensity-score overlap weighting and bottom-quartile impairment checks, without ruling out small between-arm interactions or testing randomized component contrasts. In adult ADHD, effective CBT protocols center on behavioral organization rather than cognitive disputation. We formulate five falsifiable predictions separating cognitive-skill acquisition from multi-component package response.

### Paper B2: *Clinical Psychology Review* (`~7,214` words, `89` anchor refs, `39` projected pages `<= 50`, `186`-word abstract `<= 250`)
- **Working title:** *Why Psychotherapy and Cognitive Behavioral Therapy Fail: A Critical Umbrella Review Across Outcomes, Comparators, Contexts, Delivery, and Mechanisms*
- **Included sections, tables & figures:** Sections `1 (taxonomy framing), 2 (PRISMA-P/PRIOR + AMSTAR-2/ROBIS + CCA), 3, 7, 8 (component summary), 12, 13, 14, 15 (mechanisms, Barlow UP, clinical formulation, measurement), 17 (umbrella agenda)` + `Table 1` (AMSTAR-2/ROBIS R1-R10 audit), `Table 2` (R1-R10 taxonomy), `Fig. 1A`, `Fig. 3B` (Exp 10B open Metapsy RCT sensitivity), and `Fig. 4` (patient-level failure cascade).
- **Ready-to-paste `<= 250`-word abstract (`186` words):**
  > Non-response to cognitive behavioral therapy (CBT) is often treated as a single verdict on theory or technique, yet claims that CBT fails bundle distinct propositions about average efficacy, comparator inflation, active ingredients, dropout, relapse, harms, patient heterogeneity, context, delivery, and mechanisms of change. We synthesize meta-analytic benchmarks, an expanded full-text AMSTAR-2 and ROBIS methodological audit across all ten failure domains (R1-R10), and study-unique random-effects sensitivity analyses across six open Metapsy randomized controlled trial (RCT) databases (394 unique anxiety and depression CBT trials; 271 unique response-rate trials across seven disorders). CBT retains moderate efficacy against active/care-as-usual comparators, including in low-risk-of-bias depression trials (g = 0.59) and behavioral-activation comparisons (Delta g = +0.08, p = .60), while waitlist controls (+0.35 to +0.36 g) and higher-risk trials (+0.21 g) substantially inflate headline estimates. Across 271 CBT trials, pooled absolute response is 40.0% (leaving 60.0% non-responders), premature dropout averages 16-26%, post-treatment depression relapse reaches 29-54% over 1-2 years, and trial harm monitoring remains sparse (21%) despite lower symptom deterioration than in controls. Most documented failures reflect pan-psychotherapy boundaries and service-delivery constraints rather than uniquely cognitive-component defects, motivating preregistered component-moderation trials.
