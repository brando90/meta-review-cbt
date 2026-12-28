# Venue recommendation & 50-page budget analysis

Details below come from the journals' public author pages and third-party summaries (retrieved 2026-10-21; length and formatting audit updated 12-28-2026). **Confirm limits on the official page before submission.**

| Journal | Fit | Format | Length | Notes |
|---|---|---|---|---|
| **Clinical Psychology Review** (Elsevier) **(pick)** | Best fit: publishes substantive reviews of topics germane to clinical psychology, including theoretical reviews | Elsevier `elsarticle`; APA style; **unnumbered headings**; **1–7 keywords** (currently 10 in `main.tex`); separate **Highlights**; consistent American English (standardized in Draft 4.4) | **Ordinarily up to 50 pages including references and tables** (exceptions require editorial permission); abstract up to 250 words | Expects systematic-review standards (PRISMA/PRIOR + formal RoB recommended). Draft 4.4 adds a draft PRISMA-P/PRIOR protocol and preliminary single-rater AMSTAR-2/ROBIS domain audit (`10/24` retrieved full texts). |
| Perspectives on Psychological Science (APS / SAGE) | Strong conceptual, integrative fallback; broader audience | APA 7; SAGE template | No hard word limit found; **abstract up to 200 words** | Reviews of controversies and scientific debates are a listed article type. Requires trimming abstract from `213` rendered words to `<= 200` words and focusing prose for broader psychologists. |
| Psychological Medicine (Cambridge UP) | Fits a clinically oriented review | CUP format; APA references | Review article usually up to 4,500 words, 250-word abstract, up to 5 tables/figures | Tight word budget; would require a major condensed version (~37% of current body length). |

## Draft 4.4 Length & Formatting Audit (`12-28-2026`)

| Component | Current Draft 4.4 (`elsarticle` `[preprint,12pt]`) | CPR Guideline | Gap & Action Required |
|---|---:|---:|---|
| Abstract | `213` rendered words (`210` stripped source tokens) | `<= 250` words (`<= 200` PoPS) | **PASS** for CPR (`-13` words needed if pivoting to PoPS). |
| Keywords | `10` keywords | `1–7` keywords | Prune `3` keywords in `latex/main.tex` before CPR submission. |
| Body prose + 2 tables + 3 figures + Declarations | `41` pages (pp. 1–41; `~12,100` words across 17 sections) | Unnumbered headings + Highlights required | Tighten prose `~15–20%` (`~30–31` pages) and convert headings to unnumbered before CPR submission. |
| Bibliography (`294` unique cited keys) | `37` pages (pp. 42–78) | — | **Primary driver of overrun:** `elsarticle-harv` at 12pt `preprint` uses `~7.9` references/page. |
| **Total PDF length** | **`78` pages** | **Ordinarily `<= 50` pages** | **`+28` pages over CPR ordinary limit.** Either prune redundant citations from `294` to `~135–150` primary anchors (`~18–19` ref pages) + tighten prose to `~30–31` pages, request an editorial exception, or pivot/split to *Perspectives on Psychological Science* (Open Question 6). |

See dual-family QA editorial calibration in `review/HONEST_VENUE_READINESS_ASSESSMENT_12-28-2026.md`.
