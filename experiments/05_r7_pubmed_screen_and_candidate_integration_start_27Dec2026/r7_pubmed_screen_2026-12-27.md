# R7 PubMed-Only Abstract Screen (Slices A1, A3, A4), 2026-12-27

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/evidence-screen/data/r7-pubmed-screen-2026-12-27.md>

**TLDR:** Screened all 93 unique PubMed-only records from the 12-23-2026 PubMed run (A1=35, A3=46, A4=18; 89 journal articles with abstracts plus 4 book/GeneReviews entries). No randomized trial testing baseline executive function or ADHD diagnosis as a treatment-arm moderator of CBT for anxiety in adults was found. Key new evidence: El Alaoui et al. (2015, $N=764$) found ADHD-like symptoms predicted lower adherence in routine adult iCBT for social anxiety; Bäckman et al. (2025, $N=2{,}668$) found ADHD and autism polygenic scores did not predict adult iCBT symptom change; Spaargaren et al. (2026, $N=163$) reported a positive autism-adapted iCBT-I RCT with no spillover to anxiety/depression; Kuroda et al. (2022) published the pilot RCT results of the 2013 protocol; and Matsumoto, Hamatani et al. (2024, 43 RCTs, $N=3{,}817$) published the ADHD component network meta-analysis.

Date: 12-27-2026. Single agent, title/abstract level only; not an independent duplicate screen.

## Counts and Provenance

Source scripts and raw XML/JSON receipts live in `experiments/05_r7_pubmed_screen_and_candidate_integration_start_27Dec2026/`.

| Slice | PubMed 12-23 IDs | Europe PMC 10-24 MED IDs | PubMed-only IDs | Notes |
| --- | ---: | ---: | ---: | --- |
| A1 (Autism + adult + CBT + RCT) | 39 | 4 | 35 | Adult autism trials, pilots, protocols, and reviews |
| A3 (Autism + CBT + moderator/predictor) | 111 | 65 | 46 | Mostly youth predictors, genetic PGS cohorts, and measurement studies |
| A4 (Adult ADHD + anxiety + CBT + moderator/predictor) | 39 | 21 | 18 | Mostly narrative reviews/off-topic; 2 large adult iCBT predictor cohorts |
| **Unique union (A1 ∪ A3 ∪ A4)** | — | — | **93** | 89 `PubmedArticle` with abstracts + 4 `PubmedBookArticle` (off-topic/youth) |

## High-Value Findings from PubMed-Only Records

| PMID | Slice(s) | Citation (DOI) | Design & sample | Relevant abstract finding | Verdict for manuscript |
| --- | --- | --- | --- | --- | --- |
| 25893687 | A4 | El Alaoui et al. 2015 (`10.1371/journal.pone.0124258`) | Routine-care cohort, $N=764$ adults in guided iCBT for SAD | ADHD-like symptoms predicted lower treatment adherence (observational; self-rated symptoms) | Cite in Sec 10/11 as observational adherence predictor, distinct from randomized moderation |
| 40455129 | A3, A4 | Bäckman et al. 2025 (`10.1007/s44192-025-00213-6`) | Cohort, $N=2{,}668$ adults in guided iCBT (depression, panic, SAD) | ADHD and autism PGS not associated with symptom change; educational-attainment PGS was ($B=-0.69, p=0.034$) | Cite in Sec 11 as large-sample null genetic-risk signal |
| 42472472 | A1 | Spaargaren et al. 2026 (`10.1093/sleep/zsag199`) | RCT, $N=163$ autistic adults with insomnia (i-Sleep Autism vs waitlist) | Insomnia $d=1.02\ [0.65,1.40]$ maintained at 6 mo (37.8% vs 11.1% improved); 50% completed all 5 modules; no significant effect on anxiety, depression, or daily functioning | Cite in Sec 13 (R7 autism) |
| 36417403 | A1 | Kuroda et al. 2022 (`10.1371/journal.pone.0277398`) | Pilot waitlist RCT, autistic adults (emotion regulation CBT) | Published follow-up of Kuroda 2013 protocol; modest and inconsistent effects | Cite in Sec 13 (resolves 10-24 protocol open item) |
| 40772660 | A1 | Roisenberg et al. 2025 (`10.1002/aur.70103`) | Uncontrolled pre-post, $n=71$ autistic adults, 8-wk modified group CBT | Reduced social anxiety without increasing camouflaging (CAT-Q); uncontrolled | Cite in Sec 13 as preliminary harm/acceptability counterpoint |
| 42093663 | A1 | Roisenberg et al. 2026 (`10.1002/aur.70268`) | Single-arm modified CBT, $n=32$ autistic adults with social anxiety | Higher speech-task fear extinction associated with improvement (59% vs 25% on LSAS-SR); already flagged 10-24 | Cite in Sec 13 |
| 43022349 | A1 | Taguchi et al. 2026 (`10.1016/j.invent.2026.101020`) | Pilot 3-arm feasibility RCT, $N=44$ adults with chronic pain + self-reported ASD/ADHD | 90.9% retention; both therapist-supported and self-guided digital CBT reduced pain catastrophizing vs sham ($p=.035, .006$); pilot, underpowered | Tracked in screen receipt (not primary anxiety/depression trial) |
| 35957523 | A1 | Linden et al. 2023 (`10.1177/13623613221117931`) | NMA, 71 RCTs ($N=3{,}630$) across ages in autism | Short follow-up; no clear guidance for intellectual disability; some CBT/mindfulness may help without ID | Tracked in screen receipt (supports thin-evidence framing) |
| 36404645 | A1 | Wichers et al. 2023 (`10.1017/S0033291722003415`) | Meta-analysis, 26 CBT RCTs ($n=1{,}251$) in ASD | Moderate child anxiety reduction ($g=-0.70$), small adult depression reduction ($g=-0.39$); 18/37 RCTs high RoB | Tracked in screen receipt |
| 40616403 | A3 | Chen et al. 2025 (`10.1177/13623613251349929`) | RCT secondary psychometric analysis ($n=212$ autistic children) | Child Anxiety Impact Scale outperformed conventional symptom scales for recovery detection | Tracked (reinforces R3/R7 measurement sensitivity) |

## Protocol Follow-Ups Settled (12-27-2026)

1. **Hamatani et al. (2023) ADHD component NMA protocol (`10.1136/bmjopen-2022-068547`):** Published as **Matsumoto, Hamatani, Kunisato & Mizuno (2024)**, *BMJ Mental Health*, `10.1136/bmjment-2024-301303` (43 RCTs, $N=3{,}817$). Organisational strategies ($\text{iOR}=2.03\ [1.27, 3.24]$), third-wave components ($\text{iOR}=1.95\ [1.30, 2.93]$), and problem-solving ($\text{iSMD}=0.42\ [0.01, 0.83]$ for inattention) were associated with core ADHD benefit. Integrated into Section 10.
2. **Kuroda et al. (2013) autistic-adult CBT protocol (`10.1186/1745-6215-14-231`):** Published as **Kuroda et al. (2022)**, *PLOS ONE*, `10.1371/journal.pone.0277398`. Integrated into Section 13.

## Exclusions Summary (Remaining PubMed-Only Records)

- **4 book/GeneReviews entries** (PMIDs 25210724, 26610320, 27656750, 40554639): genetic syndromes or child classroom/behavioral books.
- **Protocols without results** (e.g., PMIDs 23901031, 29203509, 29740624, 32171316, 37406026, 39357740, 40275407, 40701581, 40701602, 41514468).
- **Youth-only autism predictor/alliance/family studies** (e.g., PMIDs 22616853, 24731184, 25935374, 26031924, 26188615, 26749256, 27040557, 28004234, 30957534, 31213063, 32242453, 32511015, 33772823, 35678890, 39368459, 40461906, 40792489, 42145796, 42273397, 43005425): none tests adult ADHD/EF moderation.
- **Off-topic / non-moderator reviews or single-group/non-CBT studies** (e.g., PMIDs 17939773, 19276643, 19552859, 20000279, 22723133, 23226955, 23237021, 23944120, 25526836, 25597655, 26683528, 26797566, 27357964, 27943285, 30288430, 31610922, 32783234, 32802590, 32803413, 36820484, 37751086, 37793927, 37819688, 38490015, 38760282, 38765641, 39405518, 41008330, 41303501, 42358455).
- **Earlier adult-autism pilot RCTs already superseded or covered by Pérez-Castilla (2026) / Wichers (2023) / Linden (2023)** (PMIDs 24089423, 29234931, 31782656, 31856942, 32267168, 33557903, 36601464, 37728782, 37772160, 41392571): none tests baseline EF moderation.

## Limits

Single agent, abstract-only triage; PsycINFO/Ovid run and independent duplicate screening remain pending.
