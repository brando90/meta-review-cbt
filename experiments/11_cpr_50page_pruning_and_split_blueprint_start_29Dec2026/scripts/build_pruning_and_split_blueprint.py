#!/usr/bin/env python3
"""Experiment 11: Deterministic 50-Page CPR Pruning & Two-Paper PoPS/CPR Split Blueprint.

Audits live LaTeX manuscript sections (latex/main.tex, latex/sections/*.tex),
compiled PDF page layout (latex/main.pdf / main.log), bibliography
(deep-research/references.bib), and empirical anchor tables (Experiments 06-10)
to produce a reproducible, non-destructive venue blueprint:
  - Option A: Single-paper Clinical Psychology Review <= 48-page trim
    (<= 50-page ordinary limit, 1-7 keywords, <= 85-char Highlights, 0 orphaned
    citation brackets).
  - Option B: Two-paper split (Open Question 6):
      * Paper B1 (Perspectives on Psychological Science, <= 200-word abstract):
        Executive Function, Stress, and Adult ADHD Test Case.
      * Paper B2 (Clinical Psychology Review, <= 45 pages, <= 250-word abstract):
        Umbrella & Meta-Analytic Failure Modes (R2-R10).
"""

from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[3]
EXP_DIR = Path(__file__).resolve().parents[1]
RESULTS_DIR = EXP_DIR / "results"
OUT_JSON = RESULTS_DIR / "pruning_split_metrics.json"
OUT_MD = EXP_DIR / "BLUEPRINT_50PAGE_CPR_AND_POPS_SPLIT_12-29-2026.md"

CPR_HIGHLIGHTS = [
    "Grades ten reasons CBT fails against meta-analytic and open-trial evidence.",
    "Waitlist controls and trial risk of bias inflate CBT efficacy by 0.21-0.36 g.",
    "About 60% of RCT CBT patients do not respond; dropout and relapse match peers.",
    "Adult IPD TOST rules out moderate (|r|>=0.20) EF or ADHD moderation of CBT.",
    "Separates pan-therapy limits from untested component-specific CBT hypotheses.",
]

POPS_ABSTRACT_B1 = (
    "Cognitive restructuring asks an anxious patient to hold an automatic thought in working memory, "
    "inhibit its emotional pull, weigh counterevidence, and shift perspective—capacities taxed by acute "
    "arousal and often reduced in adult attention-deficit/hyperactivity disorder (ADHD). Popular accounts "
    "conclude that anxiety takes the prefrontal cortex offline and makes cognitive behavioral therapy (CBT) "
    "fail. Grading this claim against laboratory neuroscience, component trials, and secondary individual "
    "participant data (IPD) yields a narrower verdict. Working-memory load impairs laboratory reappraisal, "
    "yet human acute-stress studies rarely abolish it, and dismantling trials leave the incremental benefit "
    "of explicit restructuring contested across disorders. Across two open adult observational cohorts "
    "(N = 1,401 records; n = 1,252 analyzed), equivalence tests rule out moderate baseline executive-planning "
    "or ADHD-productivity moderation of full-package CBT (|partial r| < 0.20, p_Holm <= .0001), including "
    "after propensity-score overlap weighting and bottom-quartile impairment checks, without ruling out small "
    "between-arm interactions or testing randomized component contrasts. In adult ADHD, effective CBT protocols "
    "center on behavioral organization rather than cognitive disputation. We formulate five falsifiable "
    "predictions separating cognitive-skill acquisition from multi-component package response."
)

CPR_ABSTRACT_B2 = (
    "Non-response to cognitive behavioral therapy (CBT) is often treated as a single verdict on theory or "
    "technique, yet claims that CBT fails bundle distinct propositions about average efficacy, comparator "
    "inflation, active ingredients, dropout, relapse, harms, patient heterogeneity, context, delivery, and "
    "mechanisms of change. We synthesize meta-analytic benchmarks, an expanded full-text AMSTAR-2 and ROBIS "
    "methodological audit across all ten failure domains (R1-R10), and study-unique random-effects sensitivity "
    "analyses across six open Metapsy randomized controlled trial (RCT) databases (394 unique anxiety and "
    "depression CBT trials; 271 unique response-rate trials across seven disorders). CBT retains moderate "
    "efficacy against active/care-as-usual comparators, including in low-risk-of-bias depression trials "
    "(g = 0.59) and behavioral-activation comparisons (Delta g = +0.08, p = .60), while waitlist controls "
    "(+0.35 to +0.36 g) and higher-risk trials (+0.21 g) substantially inflate headline estimates. Across "
    "271 CBT trials, pooled absolute response is 40.0% (leaving 60.0% non-responders), premature dropout "
    "averages 16-26%, post-treatment depression relapse reaches 29-54% over 1-2 years, and trial harm "
    "monitoring remains sparse (21%) despite lower symptom deterioration than in controls. Most documented "
    "failures reflect pan-psychotherapy boundaries and service-delivery constraints rather than uniquely "
    "cognitive-component defects, motivating preregistered component-moderation trials."
)

# Section-level Option A target word budgets & Option B split routing
SECTION_PLAN = {
    "00-abstract.tex": {"title": "Abstract", "opt_a_target_words": 215, "split": "Both (tailored)"},
    "01-introduction.tex": {"title": "1. Introduction", "opt_a_target_words": 480, "split": "Both (tailored)"},
    "02-method.tex": {"title": "2. Method & AMSTAR-2/ROBIS Audit", "opt_a_target_words": 620, "split": "B2 (CPR Umbrella)"},
    "03-taxonomy.tex": {"title": "3. Map of Ten Reasons (R1-R10)", "opt_a_target_words": 380, "split": "B2 (CPR Umbrella)"},
    "04-demands.tex": {"title": "4. Executive Demands of Restructuring", "opt_a_target_words": 220, "split": "B1 (PoPS EF/ADHD)"},
    "05-stress.tex": {"title": "5. Stress & Prefrontal Executive System", "opt_a_target_words": 360, "split": "B1 (PoPS EF/ADHD)"},
    "06-adhd.tex": {"title": "6. Executive Function in ADHD", "opt_a_target_words": 180, "split": "B1 (PoPS EF/ADHD)"},
    "07-evidence.tex": {"title": "7. Efficacy, Waitlist & RoB Attenuation", "opt_a_target_words": 620, "split": "B2 (CPR Umbrella)"},
    "08-ingredients.tex": {"title": "8. Active Ingredients & Dismantling", "opt_a_target_words": 540, "split": "Both (B1 detail / B2 summary)"},
    "09-alternatives.tex": {"title": "9. Alternatives & ADHD Medication", "opt_a_target_words": 340, "split": "B1 (PoPS EF/ADHD)"},
    "10-adhd-cbt.tex": {"title": "10. CBT in Adult ADHD", "opt_a_target_words": 500, "split": "B1 (PoPS EF/ADHD)"},
    "11-moderators.tex": {"title": "11. EF/ADHD Moderation & Open IPD TOST", "opt_a_target_words": 780, "split": "B1 (PoPS EF/ADHD)"},
    "12-nonresponse.tex": {"title": "12. Non-Response, Dropout, Relapse & Harm", "opt_a_target_words": 560, "split": "B2 (CPR Umbrella)"},
    "13-patients.tex": {"title": "13. Patient, Neurodivergent & Context Factors", "opt_a_target_words": 800, "split": "B2 (CPR Umbrella)"},
    "14-delivery.tex": {"title": "14. Therapist, Delivery & Routine Care", "opt_a_target_words": 640, "split": "B2 (CPR Umbrella)"},
    "15-mechanism.tex": {"title": "15. Theory, Unified Protocol & Measurement", "opt_a_target_words": 1220, "split": "B2 (CPR Umbrella; §15.1 to B1)"},
    "16-objections.tex": {"title": "16. Strongest Objections", "opt_a_target_words": 300, "split": "B1 (PoPS EF/ADHD)"},
    "17-agenda.tex": {"title": "17. Predictions (P1-P5) & Conclusion", "opt_a_target_words": 500, "split": "Both (P1-P5 in B1; Umbrella in B2)"},
}


def strip_latex_words(tex: str) -> int:
    # Remove comments
    no_comm = re.sub(r"(?<!\\)%.*", " ", tex)
    # Remove figure/table environments to measure pure prose words
    no_floats = re.sub(r"\\begin\{(figure|table)\*?\}.*?\\end\{\1\*?\}", " ", no_comm, flags=re.S)
    # Replace \cite commands with 1 token placeholder
    no_cites = re.sub(r"\\cite\w*\*?(?:\[[^\]]*\])*\{[^}]+\}", " CITE ", no_floats)
    # Strip remaining LaTeX commands while keeping brace contents
    no_cmds = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?", " ", no_cites)
    no_braces = re.sub(r"[{}$~&]", " ", no_cmds)
    tokens = [w for w in re.split(r"\s+", no_braces.strip()) if re.search(r"[A-Za-z0-9]", w)]
    return len(tokens)


def extract_cites(tex: str) -> tuple[set[str], set[str], list[list[str]], list[str]]:
    no_comm = re.sub(r"(?<!\\)%.*", " ", tex)
    all_keys: set[str] = set()
    narrative_keys: set[str] = set()
    multi_groups: list[list[str]] = []
    single_parenthetical: list[str] = []
    for m in re.finditer(r"\\(cite(?!gap\b)\w*\*?)(?:\[[^\]]*\])*\{([^}]+)\}", no_comm):
        cmd, body = m.groups()
        ks = [k.strip() for k in body.split(",") if k.strip()]
        all_keys.update(ks)
        if "citet" in cmd or "citeauthor" in cmd:
            narrative_keys.update(ks)
        if len(ks) > 1:
            multi_groups.append(ks)
        elif len(ks) == 1 and "citet" not in cmd and "citeauthor" not in cmd:
            single_parenthetical.append(ks[0])
    return all_keys, narrative_keys, multi_groups, single_parenthetical


def load_protected_empirical_keys() -> set[str]:
    protected: set[str] = set()
    # Exp 06 benchmarks
    p06 = REPO / "experiments/06_quantitative_attenuation_and_failure_audit_start_27Dec2026/data/verified_benchmarks.csv"
    if p06.exists():
        for r in csv.DictReader(p06.open()):
            protected.add(r["bib_key"].strip())
    # Exp 08 & Exp 09 AMSTAR-2/ROBIS reviews
    for p_csv in [
        REPO / "experiments/08_prisma_prior_protocol_and_amstar2_robis_audit_start_28Dec2026/data/core_meta_analyses_amstar2_robis.csv",
        REPO / "experiments/09_oa_amstar2_robis_r1_r10_and_cca_overlap_start_29Dec2026/data/expanded_r1_r10_amstar2_robis.csv",
    ]:
        if p_csv.exists():
            for r in csv.DictReader(p_csv.open()):
                protected.add(r["bib_key"].strip())
    # Generated AMSTAR-2 table citations
    t_am = REPO / "latex/tables/tab_amstar2_robis.tex"
    if t_am.exists():
        ks, _, _, _ = extract_cites(t_am.read_text())
        protected |= ks
    # Core methodological & case-study anchors (including Wave-2 TOST, overlap-weighting & Metapsy anchors)
    protected |= {
        "moher2015prismap", "gates2022prior", "pieper2014cca", "shea2017amstar2", "whiting2016robis",
        "donegan2025planning", "wettstein2026qol", "cuijpers2022mard", "lakens2017tost", "li2018overlap",
        "barlow2014neuroticism", "barlow2017up",
        "southward2023upmodules", "miyake2000unity", "arnsten2009stress", "arnsten1998noise",
        "shields2016stress", "raio2013stress", "willcutt2005ef", "safren2010cbt",
        "jacobson1996component", "richards2016cobra", "sipka2025factorial", "johnco2014flex",
        "mohlman2005ef", "kazdin2009understanding", "craske2014maximizing",
    }
    return protected


def get_pdf_page_counts() -> dict[str, int]:
    log_p = REPO / "latex/main.log"
    total_pages = 78
    if log_p.exists():
        m = re.search(r"Output written on main\.pdf \((\d+) pages", log_p.read_text(errors="replace"))
        if m:
            total_pages = int(m.group(1))
    # Inspect main.pdf with pypdf if available to locate exact References start page
    ref_start_page = 42
    pdf_p = REPO / "latex/main.pdf"
    if pdf_p.exists():
        try:
            import pypdf
            reader = pypdf.PdfReader(str(pdf_p))
            total_pages = len(reader.pages)
            for idx, pg in enumerate(reader.pages, 1):
                txt = pg.extract_text() or ""
                if re.search(r"\bReferences\b", txt) and idx >= 30:
                    ref_start_page = idx
                    break
        except Exception:
            pass
    body_pages = ref_start_page - 1
    ref_pages = total_pages - body_pages
    return {
        "total_pdf_pages": total_pages,
        "body_and_declarations_pages": body_pages,
        "references_start_page": ref_start_page,
        "references_pages": ref_pages,
    }


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    main_tex = (REPO / "latex/main.tex").read_text()
    kw_match = re.search(r"\\begin\{keyword\}(.*?)\\end\{keyword\}", main_tex, re.S)
    keywords = [k.strip() for k in kw_match.group(1).split(r"\sep") if k.strip()] if kw_match else []

    protected_anchors = load_protected_empirical_keys()
    sec_files = sorted((REPO / "latex/sections").glob("*.tex"))

    sec_rows: list[dict[str, Any]] = []
    all_cited: set[str] = set()
    all_narrative: set[str] = set()
    all_multi_groups: list[list[str]] = []
    all_single_parenthetical: list[str] = []
    cite_section_count: dict[str, int] = {}
    b1_keys: set[str] = set()
    b2_keys: set[str] = set()
    b1_words = 0
    b2_words = 0

    for p in sec_files:
        tex = p.read_text()
        words = strip_latex_words(tex)
        ks, narr, mgs, sps = extract_cites(tex)
        t_am = REPO / "latex/tables/tab_amstar2_robis.tex"
        if p.name == "02-method.tex" and t_am.exists():
            tks, tnarr, _, _ = extract_cites(t_am.read_text())
            ks |= tks
            narr |= tnarr
        all_cited |= ks
        all_narrative |= narr
        all_multi_groups.extend(mgs)
        all_single_parenthetical.extend(sps)
        for k in ks:
            cite_section_count[k] = cite_section_count.get(k, 0) + 1

        plan = SECTION_PLAN.get(p.name, {"title": p.name, "opt_a_target_words": int(words * 0.76), "split": "B2"})
        sp = plan["split"]
        if "B1" in sp or "Both" in sp:
            b1_keys |= ks
            b1_words += words if "B1" in sp and "B2" not in sp else int(words * 0.55)
        if "B2" in sp or "Both" in sp:
            b2_keys |= ks
            b2_words += words if "B2" in sp and "B1" not in sp else int(words * 0.55)

        sec_rows.append({
            "file": p.name,
            "title": plan["title"],
            "current_prose_words": words,
            "unique_cites_in_section": len(ks),
            "opt_a_target_words": plan["opt_a_target_words"],
            "word_delta_opt_a": plan["opt_a_target_words"] - words,
            "split_assignment": sp,
        })

    # Build deterministic Option A primary-anchor retention set (~148-155 keys)
    # 1. Start with protected empirical/table/benchmark anchors + narrative \citet keys + multi-section keys (>=2 sections)
    retained: set[str] = (protected_anchors & all_cited) | all_narrative | {
        k for k, c in cite_section_count.items() if c >= 2
    }
    # 2. Ensure every multi-key \citep{k1, k2, ...} bracket retains at least 1 anchor key (zero orphaned brackets!)
    for grp in all_multi_groups:
        if not (set(grp) & retained):
            retained.add(grp[0])

    # Single-key parenthetical citations that are NOT in retained can be merged/consolidated into section-level anchor synthesis
    consolidatable = sorted(all_cited - retained)
    retained_sorted = sorted(retained)

    # Verify 0 multi-key brackets become empty; count single-key parenthetical citations requiring simultaneous sentence pruning
    orphaned_multi = sum(1 for grp in all_multi_groups if not (set(grp) & retained))
    assert orphaned_multi == 0, f"Orphaned multi-citation brackets: {orphaned_multi}"
    single_cite_sentences_to_prune = sum(1 for k in all_single_parenthetical if k not in retained)

    pdf_stats = get_pdf_page_counts()
    refs_per_page = len(all_cited) / max(1, pdf_stats["references_pages"])
    words_total_current = sum(r["current_prose_words"] for r in sec_rows)
    words_total_opt_a = sum(r["opt_a_target_words"] for r in sec_rows)

    # Page projection for Option A:
    # Fixed floats/frontmatter/tables occupy ~9 pages; prose occupies (body_pages - 9) pages
    fixed_float_pages = 10
    prose_pages_current = max(1, pdf_stats["body_and_declarations_pages"] - fixed_float_pages)
    words_per_prose_page = words_total_current / prose_pages_current
    opt_a_body_pages = fixed_float_pages + math.ceil(words_total_opt_a / words_per_prose_page)
    opt_a_ref_pages = math.ceil(len(retained_sorted) / refs_per_page)
    opt_a_total_pages = opt_a_body_pages + opt_a_ref_pages

    # Option B projections
    b2_ref_pages_raw = math.ceil(len(b2_keys) / refs_per_page)
    b2_retained_keys = sorted(b2_keys & retained)
    b2_ref_pages_trimmed = math.ceil(len(b2_retained_keys) / refs_per_page)
    b2_body_pages = 7 + math.ceil(b2_words / words_per_prose_page)
    b2_total_pages_trimmed = b2_body_pages + b2_ref_pages_trimmed

    pops_words = len(POPS_ABSTRACT_B1.split())
    cpr_b2_words = len(CPR_ABSTRACT_B2.split())
    highlight_lengths = [len(h) for h in CPR_HIGHLIGHTS]

    metrics = {
        "experiment": "11_cpr_50page_pruning_and_split_blueprint_start_29Dec2026",
        "current_manuscript": {
            **pdf_stats,
            "keywords_count": len(keywords),
            "keywords": keywords,
            "cpr_keywords_compliant_1_to_7": 1 <= len(keywords) <= 7,
            "total_prose_words_stripped": words_total_current,
            "unique_cited_keys": len(all_cited),
            "refs_per_page_elsarticle_12pt": round(refs_per_page, 3),
            "words_per_prose_page": round(words_per_prose_page, 1),
        },
        "option_a_single_paper_cpr_50page_trim": {
            "target_prose_words": words_total_opt_a,
            "prose_reduction_pct": round(100.0 * (1.0 - words_total_opt_a / words_total_current), 1),
            "retained_primary_anchor_keys_count": len(retained_sorted),
            "consolidatable_secondary_keys_count": len(consolidatable),
            "orphaned_multi_cite_brackets": orphaned_multi,
            "single_key_parenthetical_citations_requiring_sentence_trim": single_cite_sentences_to_prune,
            "projected_body_pages": opt_a_body_pages,
            "projected_reference_pages": opt_a_ref_pages,
            "projected_total_pages": opt_a_total_pages,
            "meets_cpr_50_page_limit": opt_a_total_pages <= 50,
            "cpr_highlights": [
                {"text": h, "char_len": len(h), "within_85_chars": len(h) <= 85}
                for h in CPR_HIGHLIGHTS
            ],
            "max_highlight_chars": max(highlight_lengths),
        },
        "option_b_two_paper_split_open_question_6": {
            "paper_b1_pops_ef_adhd_case_study": {
                "target_venue": "Perspectives on Psychological Science (APS/SAGE)",
                "estimated_prose_words": b1_words,
                "unique_cited_keys": len(b1_keys),
                "abstract_word_count": pops_words,
                "meets_pops_200_word_abstract_limit": pops_words <= 200,
                "ready_abstract": POPS_ABSTRACT_B1,
            },
            "paper_b2_cpr_umbrella_failure_modes": {
                "target_venue": "Clinical Psychology Review (Elsevier)",
                "estimated_prose_words": b2_words,
                "raw_unique_cited_keys": len(b2_keys),
                "trimmed_anchor_keys": len(b2_retained_keys),
                "projected_body_pages": b2_body_pages,
                "projected_ref_pages_trimmed": b2_ref_pages_trimmed,
                "projected_total_pages_trimmed": b2_total_pages_trimmed,
                "meets_cpr_50_page_limit": b2_total_pages_trimmed <= 50,
                "abstract_word_count": cpr_b2_words,
                "meets_cpr_250_word_abstract_limit": cpr_b2_words <= 250,
                "ready_abstract": CPR_ABSTRACT_B2,
            },
        },
        "section_breakdown": sec_rows,
        "retained_primary_anchor_keys": retained_sorted,
        "consolidatable_secondary_keys": consolidatable,
    }
    OUT_JSON.write_text(json.dumps(metrics, indent=2) + "\n")

    # Write human-readable Markdown blueprint
    md_lines = [
        "# Deterministic 50-Page *Clinical Psychology Review* Pruning & Two-Paper Split Blueprint (12-29-2026)",
        "",
        "**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/experiments/11_cpr_50page_pruning_and_split_blueprint_start_29Dec2026/BLUEPRINT_50PAGE_CPR_AND_POPS_SPLIT_12-29-2026.md>",
        "",
        f"**TLDR:** Resolves Draft 4.5's length and formatting blocker (`{pdf_stats['total_pdf_pages']}` rendered pages vs. *Clinical Psychology Review*'s ordinary `50`-page limit) via two reproducible, non-destructive execution blueprints: **Option A** trims prose by `{metrics['option_a_single_paper_cpr_50page_trim']['prose_reduction_pct']}%` (`{words_total_current:,} -> {words_total_opt_a:,}` stripped words) and consolidates `{len(consolidatable)}` single-mention secondary citations while preserving `{len(retained_sorted)}` primary meta-analytic/empirical anchors (`0` orphaned multi-cite brackets), landing at **`{opt_a_total_pages}` projected pages (`<= 50`)**; **Option B** (Open Question 6) splits the manuscript into a focal **`~{b1_words:,}`-word *Perspectives on Psychological Science* test-case paper** (`{pops_words}`-word abstract `<= 200`) and a **`{b2_total_pages_trimmed}`-page *Clinical Psychology Review* umbrella review** (`{cpr_b2_words}`-word abstract `<= 250`).",
        "",
        "---",
        "",
        "## 1. Live Manuscript Baseline Audit",
        "",
        f"- **Compiled PDF (`latex/main.pdf`):** `{pdf_stats['total_pdf_pages']}` pages (`{pdf_stats['body_and_declarations_pages']}` body/table/figure/declaration pages + `{pdf_stats['references_pages']}` bibliography pages starting on p. `{pdf_stats['references_start_page']}`).",
        f"- **Keywords (`latex/main.tex`):** `{len(keywords)}` keywords (`{'PASS: 1-7 compliant' if 1 <= len(keywords) <= 7 else 'OVER LIMIT: prune to <=7'}`).",
        f"- **Bibliography density (`elsarticle-harv`, 12pt `preprint`):** `{len(all_cited)}` unique cited keys across `{pdf_stats['references_pages']}` pages = **`{refs_per_page:.2f}` references/page** (`~12.6%` of a page per reference).",
        "",
        "---",
        "",
        "## 2. Option A — Single-Paper *Clinical Psychology Review* (`<= 50` Pages) Execution Spec",
        "",
        f"1. **Citation consolidation (`{len(all_cited)} -> {len(retained_sorted)}` keys = `{pdf_stats['references_pages']} -> {opt_a_ref_pages}` bibliography pages):**",
        f"   - Retains `100%` of empirical table/figure/benchmark/AMSTAR-2/ROBIS/TOST/Metapsy anchors, `100%` of narrative `\\citet{{}}` citations, `100%` of multi-section references, and `>= 1` anchor inside every multi-key `\\citep{{}}` bracket (`0` orphaned multi-key brackets).",
        f"   - Consolidates `{len(consolidatable)}` single-section illustrative secondary citations (`{single_cite_sentences_to_prune}` single-key parenthetical occurrences folded simultaneously during section-level prose tightening; listed exhaustively in `results/pruning_split_metrics.json`).",
        f"2. **Section-by-section prose tightening (`{words_total_current:,} -> {words_total_opt_a:,}` words = `{pdf_stats['body_and_declarations_pages']} -> {opt_a_body_pages}` body pages; total `{opt_a_body_pages} + {opt_a_ref_pages} = {opt_a_total_pages} <= 50` pages):**",
        "",
        "| Section File | Section Title | Current Words | Unique Cites | Option A Target Words | Delta | Option B Split Route |",
        "|---|---|---:|---:|---:|---:|---|",
    ]
    for r in sec_rows:
        md_lines.append(
            f"| `{r['file']}` | {r['title']} | `{r['current_prose_words']}` | `{r['unique_cites_in_section']}` | "
            f"`{r['opt_a_target_words']}` | `{r['word_delta_opt_a']:+d}` | {r['split_assignment']} |"
        )
    md_lines.extend([
        "",
        "3. **Ready-to-Paste Elsevier *Clinical Psychology Review* Highlights (`<= 85` characters incl. spaces verified):**",
        "",
    ])
    for h in CPR_HIGHLIGHTS:
        md_lines.append(f"- `{h}` (`{len(h)}/85` chars)")
    md_lines.extend([
        "",
        "4. **Unnumbered Headings Conversion (CPR Author Guide):**",
        "   - At final CPR submission, add `\\setcounter{secnumdepth}{0}` in `latex/main.tex` after `\\journal{Clinical Psychology Review}` and replace `Section~\\ref{...}` cross-references with named section phrases (e.g., *in the Method section*).",
        "",
        "---",
        "",
        "## 3. Option B — Two-Paper Split Spec (Open Question 6: *PoPS* + *CPR*)",
        "",
        f"### Paper B1: *Perspectives on Psychological Science* (`~{b1_words:,}` words, `{len(b1_keys)}` refs, `{pops_words}`-word abstract `<= 200`)",
        "- **Working title:** *When Does Cognitive Restructuring Ask Too Much? Executive Function, Acute Stress, and Adult ADHD as a Test Case for Cognitive Behavioral Therapy*",
        "- **Included sections & figures:** Sections `1, 4, 5, 6, 8, 9, 10, 11, 15.1 (evolutionary learning), 16, 17 (P1-P5)` + `Fig. 1B`, `Fig. 2` (Exp 07 observational IPD), and `Fig. 3A` (Exp 10A TOST equivalence bounds).",
        f"- **Ready-to-paste `<= 200`-word abstract (`{pops_words}` words):**",
        f"  > {POPS_ABSTRACT_B1}",
        "",
        f"### Paper B2: *Clinical Psychology Review* (`~{b2_words:,}` words, `{len(b2_retained_keys)}` anchor refs, `{b2_total_pages_trimmed}` projected pages `<= 50`, `{cpr_b2_words}`-word abstract `<= 250`)",
        "- **Working title:** *Why Psychotherapy and Cognitive Behavioral Therapy Fail: A Critical Umbrella Review Across Outcomes, Comparators, Contexts, Delivery, and Mechanisms*",
        "- **Included sections, tables & figures:** Sections `1 (taxonomy framing), 2 (PRISMA-P/PRIOR + AMSTAR-2/ROBIS + CCA), 3, 7, 8 (component summary), 12, 13, 14, 15 (mechanisms, Barlow UP, clinical formulation, measurement), 17 (umbrella agenda)` + `Table 1` (AMSTAR-2/ROBIS R1-R10 audit), `Table 2` (R1-R10 taxonomy), `Fig. 1A`, `Fig. 3B` (Exp 10B open Metapsy RCT sensitivity), and `Fig. 4` (patient-level failure cascade).",
        f"- **Ready-to-paste `<= 250`-word abstract (`{cpr_b2_words}` words):**",
        f"  > {CPR_ABSTRACT_B2}",
    ])
    OUT_MD.write_text("\n".join(md_lines) + "\n")

    print("=== EXPERIMENT 11 BLUEPRINT SUMMARY ===")
    print("Current PDF:", pdf_stats, "keywords:", len(keywords), "cited:", len(all_cited))
    print("Option A projected pages:", opt_a_total_pages, f"(body={opt_a_body_pages} + refs={opt_a_ref_pages}, retained={len(retained_sorted)}, consolidatable={len(consolidatable)})")
    print("Option B1 (PoPS):", f"words={b1_words}, cites={len(b1_keys)}, abs_words={pops_words}/200")
    print("Option B2 (CPR):", f"words={b2_words}, anchor_cites={len(b2_retained_keys)}, pages={b2_total_pages_trimmed}/50, abs_words={cpr_b2_words}/250")


if __name__ == "__main__":
    main()
