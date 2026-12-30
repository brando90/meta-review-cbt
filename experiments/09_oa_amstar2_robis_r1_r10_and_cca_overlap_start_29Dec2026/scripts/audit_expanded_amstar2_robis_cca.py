#!/usr/bin/env python3
"""Experiment 09: Expanded Open-Access AMSTAR-2 & ROBIS (Phase 3) Audit Across R1-R10 + CCA Overlap.

Advances Experiment 08 (10/24 full-text reviews, 8/10 in R3, 0 in R7/R8, no ROBIS
Phase 3, no computed Corrected Covered Area [CCA] matrix) to:
  1. 48 core and domain-anchor cited systematic reviews/meta-analyses spanning
     ALL TEN failure explanations (R1-R10), with 35/48 (72.9%) full-text-verified
     via PMC XML/HTML or open-access institutional-repository PDFs (10/10 reasons
     R1-R10 covered with >= 1 full-text review; 12 paywalled + 1 PDF-only PMC
     stub strictly preserved as Pending Full Text without guessing from abstracts).
  2. Full single-rater preliminary ROBIS Phase 3 overall risk-of-bias judgments
     (Low / Unclear / High; Whiting et al., 2016) alongside Shea et al. (2017)
     AMSTAR-2 critical-domain ratings (supporting Yes, Partial_Yes, No_MA for
     narrative systematic reviews without meta-analysis, N_A_Umbrella for
     umbrella overviews, and main vs. strict supplement excluded-list rules).
  3. Exact deterministic Corrected Covered Area (CCA; Pieper et al., 2014)
     primary-study overlap matrices computed across open-access Depression and
     Anxiety CBT trial syntheses, quantifying why cross-review point estimates
     must not be pooled as independent studies.
"""

from __future__ import annotations

import collections
import csv
import io
import json
import re
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[3]
EXP_DIR = Path(__file__).resolve().parents[1]
CSV_PATH = EXP_DIR / "data" / "expanded_r1_r10_amstar2_robis.csv"
OUT_JSON = EXP_DIR / "results" / "expanded_amstar2_robis_cca_summary.json"
OUT_CCA_CSV = EXP_DIR / "data" / "cca_primary_study_overlap_matrix.csv"
OUT_TEX = REPO / "latex" / "tables" / "tab_amstar2_robis.tex"

CRITICAL_DOMAINS = [
    "i2_protocol",
    "i4_search",
    "i7_excluded_list",
    "i9_rob_tool",
    "i11_stat_methods",
    "i13_rob_interp",
    "i15_pub_bias",
]
ROBIS_DOMAINS = ["robis_d1", "robis_d2", "robis_d3", "robis_d4"]
ALL_REASONS = [f"R{i}" for i in range(1, 11)]


def load_bib_dois() -> dict[str, str]:
    text = (REPO / "deep-research" / "references.bib").read_text()
    out: dict[str, str] = {}
    for m in re.finditer(r"^@\w+\{([^,]+),\n(.*?)^\}\s*$", text, re.M | re.S):
        k, body = m.groups()
        fields = dict(re.findall(r"^\s+(\w+)\s*=\s*\{(.*)\},?\s*$", body, re.M))
        out[k] = fields.get("doi", "").strip().lower()
    return out


def score_amstar2(row: dict[str, str], strict_supp: bool = False) -> dict[str, Any]:
    """Shea et al. (2017) AMSTAR-2 critical-domain rating (Yes, Partial_Yes, No_MA, N_A_Umbrella)."""
    if row["access_level"] != "FULL_TEXT_VERIFIED":
        return {"critical_flaws": None, "flawed_domains": [], "rating": "Pending Full Text"}

    flaws = []
    for d in CRITICAL_DOMAINS:
        val = row[d].strip()
        if val in ("Yes", "Partial_Yes", "No_MA", "N_A_Umbrella"):
            continue
        if val == "Yes_In_Supp" and not strict_supp:
            continue
        flaws.append(d)

    n_flaws = len(flaws)
    if n_flaws == 0:
        rating = "High/Moderate (0 critical flaws)"
    elif n_flaws == 1:
        rating = "Low (1 critical flaw)"
    else:
        rating = f"Critically Low ({n_flaws} critical flaws)"

    if row.get("review_type") == "Umbrella_Overview":
        rating = f"{rating} [Umbrella]"
    return {"critical_flaws": n_flaws, "flawed_domains": flaws, "rating": rating}


def score_robis_domains(row: dict[str, str]) -> str:
    if row["access_level"] != "FULL_TEXT_VERIFIED":
        return "Pending Full Text"
    vals = [row[d].strip() for d in ROBIS_DOMAINS]
    if "High" in vals:
        return "High"
    if "Unclear" in vals:
        return "Unclear"
    return "Low"


def normalize_study_tag(raw: str, fallback_year: str = "", fallback_ref: str = "") -> str | None:
    """Normalize primary trial label 'van Ballegooijen, 2013' or '1. Andersson et al. (2005)' to 'vanballegooijen_2013'."""
    s = unicodedata.normalize("NFKD", raw.strip()).encode("ascii", "ignore").decode("ascii")
    s = re.sub(r"^\s*\d+\.\s*", "", s)
    yr_m = re.search(r"\b(19\d\d|20[012]\d)([a-c])?\b", s)
    yr = ""
    suf = ""
    if yr_m:
        yr = yr_m.group(1)
        suf = (yr_m.group(2) or "").lower()
        prefix = s[: yr_m.start()]
    else:
        fy_m = re.search(r"\b(19\d\d|20[012]\d)([a-c])?\b", fallback_year.strip() or fallback_ref.strip())
        if not fy_m:
            return None
        yr = fy_m.group(1)
        suf = (fy_m.group(2) or "").lower()
        # Use full surname before comma/initial from fallback_ref if raw truncated hyphenated surname (e.g. 'Crits' -> 'Crits-Christoph')
        ref_ascii = unicodedata.normalize("NFKD", fallback_ref.strip()).encode("ascii", "ignore").decode("ascii")
        ref_lead = re.split(r",|\(|\b(?:19|20)\d\d\b", ref_ascii)[0].strip()
        ref_toks = ref_lead.split()
        if len(ref_toks) >= 2 and re.fullmatch(r"[A-Z]{1,3}\.?", ref_toks[-1]):
            ref_lead = " ".join(ref_toks[:-1])
        prefix = ref_lead if ref_lead and ref_lead.lower().startswith(s.lower()[:4]) else s

    lead = re.split(r",|&|\band\b|\bet\s+al\.?|\(", prefix, maxsplit=1, flags=re.I)[0].strip()
    toks = lead.split()
    if len(toks) >= 2 and re.fullmatch(r"[A-Z]{1,3}\.?", toks[-1]):
        lead = " ".join(toks[:-1])
    surname = re.sub(r"[^a-z]", "", lead.lower())
    if not surname:
        return None
    return f"{surname}_{yr}{suf}"


def compute_cca(study_sets: dict[str, set[str]]) -> dict[str, Any]:
    """Compute Pieper et al. (2014) Corrected Covered Area: CCA = (N - r) / (r * c - r)."""
    names = list(study_sets.keys())
    c = len(names)
    union_studies = sorted(set().union(*study_sets.values()))
    r = len(union_studies)
    n_occ = sum(len(s) for s in study_sets.values())
    denom = r * c - r
    cca = (n_occ - r) / denom if denom > 0 else 0.0
    if cca <= 0.05:
        band = "Slight (0-5%)"
    elif cca <= 0.10:
        band = "Moderate (6-10%)"
    elif cca <= 0.15:
        band = "High (11-15%)"
    else:
        band = "Very High (>15%)"

    pairwise: list[dict[str, Any]] = []
    for i in range(c):
        for j in range(i + 1, c):
            s1, s2 = study_sets[names[i]], study_sets[names[j]]
            inter = len(s1 & s2)
            uni = len(s1 | s2)
            smaller = min(len(s1), len(s2))
            pairwise.append({
                "source_a": names[i],
                "k_a": len(s1),
                "source_b": names[j],
                "k_b": len(s2),
                "shared_studies": inter,
                "jaccard_pct": round(100.0 * inter / max(1, uni), 2),
                "containment_of_smaller_pct": round(100.0 * inter / max(1, smaller), 2),
            })
    return {
        "c_sources": c,
        "N_occurrences": n_occ,
        "r_unique_primary_studies": r,
        "cca": cca,
        "cca_pct": round(100.0 * cca, 2),
        "pieper_band": band,
        "per_source_k": {k: len(v) for k, v in study_sets.items()},
        "pairwise_overlap": pairwise,
    }


def build_cca_audit() -> dict[str, Any]:
    """Compute exact CCA matrices across cached open-access trial tables (Metapsy + OA XML tables)."""
    exp10_cache = REPO / "_build" / "exp10_cache"
    exp09_probe = REPO / "_build" / "exp09_oa_probe"

    def load_metapsy_cbt_studies(fname: str, cbt_arms: tuple[str, ...] = ("cbt", "ct")) -> set[str]:
        p = exp10_cache / fname
        txt = p.read_text(encoding="utf-8", errors="replace")
        rows = list(csv.DictReader(io.StringIO(txt), delimiter=";"))
        out: set[str] = set()
        for r in rows:
            a1 = str(r.get("condition_arm1", "")).strip().lower()
            if a1 in cbt_arms:
                tag = normalize_study_tag(str(r.get("study", "")))
                if tag:
                    out.add(tag)
        return out

    def load_response_cbt_studies(disorders: set[str]) -> set[str]:
        p = exp10_cache / "metapsy_response.csv"
        txt = p.read_text(encoding="utf-8", errors="replace")
        rows = list(csv.DictReader(io.StringIO(txt), delimiter=";"))
        out: set[str] = set()
        for r in rows:
            if (
                str(r.get("therapy", "")).strip() == "Cognitive Behavior Therapy"
                and str(r.get("disorder", "")).strip() in disorders
            ):
                tag = normalize_study_tag(
                    str(r.get("study", "")),
                    fallback_year=str(r.get("year", "")),
                    fallback_ref=str(r.get("reference", "")),
                )
                if tag:
                    out.add(tag)
        return out

    # Extract Ebert et al. (2016, PMC5560500) Table 1 primary iCBT RCTs directly from cached XML
    ebert_studies: set[str] = set()
    ebert_xml = exp09_probe / "Ebert2016Deterioration.xml"
    if ebert_xml.exists():
        root = ET.fromstring(ebert_xml.read_text(errors="replace"))
        for tw in root.findall(".//table-wrap"):
            lbl = "".join(tw.findtext(".//label") or "")
            if "1" in lbl:
                for tr in tw.findall(".//tbody/tr"):
                    tds = tr.findall("./td")
                    if tds:
                        c0 = " ".join("".join(tds[0].itertext()).split())
                        tag = normalize_study_tag(c0)
                        if tag:
                            ebert_studies.add(tag)
                break

    # Extract Ougrin (2011, PMC3347982) Tables 1-4 anxiety CT vs Exposure RCTs from cached XML
    ougrin_studies: set[str] = set()
    ougrin_xml = exp09_probe / "ougrin2011exposure.xml"
    if ougrin_xml.exists():
        root = ET.fromstring(ougrin_xml.read_text(errors="replace"))
        for tw in root.findall(".//table-wrap"):
            for tr in tw.findall(".//tbody/tr"):
                tds = tr.findall("./td")
                if tds:
                    c0 = " ".join("".join(tds[0].itertext()).split())
                    tag = normalize_study_tag(c0)
                    if tag:
                        ougrin_studies.add(tag)

    dep_sets = {
        "Metapsy_Depression_CBT_Efficacy (Cuijpers 2023/2025 corpus)": load_metapsy_cbt_studies("metapsy_depression.csv"),
        "Metapsy_Depression_CBT_Response (8-disorder response corpus)": load_response_cbt_studies({"Depression"}),
        "Ebert_2016_iCBT_Deterioration_IPDMA (Table 1)": ebert_studies,
    }
    dep_efficacy_vs_response_2way = compute_cca({
        "Metapsy_Depression_CBT_Efficacy": dep_sets["Metapsy_Depression_CBT_Efficacy (Cuijpers 2023/2025 corpus)"],
        "Metapsy_Depression_CBT_Response": dep_sets["Metapsy_Depression_CBT_Response (8-disorder response corpus)"],
    })

    anx_sets = {
        "Metapsy_GAD_CBT": load_metapsy_cbt_studies("metapsy_gad.csv"),
        "Metapsy_Panic_CBT": load_metapsy_cbt_studies("metapsy_panic.csv"),
        "Metapsy_SAD_CBT": load_metapsy_cbt_studies("metapsy_sad.csv"),
        "Metapsy_Transdiagnostic_CBT": load_metapsy_cbt_studies("metapsy_transdiag.csv"),
        "Metapsy_Anxiety_CBT_Response (GAD+Panic+SAD)": load_response_cbt_studies(
            {"Generalized Anxiety Disorder", "Panic Disorder", "Social Anxiety Disorder"}
        ),
        "Ougrin_2011_CT_vs_Exposure (Tables 1-4)": ougrin_studies,
    }

    dep_cca = compute_cca(dep_sets)
    anx_cca = compute_cca(anx_sets)

    # Write pairwise overlap CSV
    OUT_CCA_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CCA_CSV.open("w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["cluster", "source_a", "k_a", "source_b", "k_b", "shared_studies", "jaccard_pct", "containment_of_smaller_pct"],
            lineterminator="\n",
        )
        writer.writeheader()
        for row in dep_cca["pairwise_overlap"]:
            writer.writerow({"cluster": "Depression_CBT_Syntheses", **row})
        for row in anx_cca["pairwise_overlap"]:
            writer.writerow({"cluster": "Anxiety_Transdiagnostic_CBT_Syntheses", **row})

    return {
        "depression_cbt_3source_cluster": dep_cca,
        "depression_efficacy_vs_response_2way": dep_efficacy_vs_response_2way,
        "anxiety_transdiagnostic_6source_cluster": anx_cca,
    }


def short_cell(val: str) -> str:
    mapping = {
        "Yes": "Yes",
        "Partial_Yes": "Part.",
        "Yes_In_Supp": "Supp*",
        "No": "No",
        "No_Counts_Only": "No*",
        "No_MA": "NoMA",
        "N_A_Umbrella": "N/A\\textsuperscript{$\\dagger$}",
        "Low": "Low",
        "Unclear": "Unclear",
        "High": "High",
        "UA": "--",
    }
    return mapping.get(val, val)


def compact_rating(rating: str) -> str:
    r = rating.replace(" [Umbrella]", "\\textsuperscript{$\\dagger$}")
    r = r.replace("High/Moderate (0 critical flaws)", "High/Mod")
    r = r.replace("Low (1 critical flaw)", "Low")
    r = re.sub(r"Critically Low \(\d+ critical flaws\)", "Crit. Low", r)
    return r


def write_latex_table(records: list[dict[str, Any]], cca_res: dict[str, Any]) -> None:
    OUT_TEX.parent.mkdir(parents=True, exist_ok=True)
    ft = [r for r in records if r["access_level"] == "FULL_TEXT_VERIFIED"]
    n_pending = sum(1 for r in records if r["access_level"] != "FULL_TEXT_VERIFIED")
    dep_cca_pct = cca_res["depression_cbt_3source_cluster"]["cca_pct"]
    anx_cca_pct = cca_res["anxiety_transdiagnostic_6source_cluster"]["cca_pct"]

    lines = [
        r"\begin{table}[!tp]",
        r"\centering\tiny",
        r"\setlength{\tabcolsep}{2.4pt}",
        r"\renewcommand{\arraystretch}{1.04}",
        r"\resizebox{\textwidth}{!}{%",
        r"\begin{tabular}{@{}llccccccccll@{}}",
        r"\toprule",
        r"Review & Reasons & I2 & I4 & I7 & I9 & I11 & I13 & I15 & ROBIS (D1--D4 / Ph3) & AMSTAR-2 (main / strict) \\ \midrule",
    ]
    for r in ft:
        s_main = compact_rating(r["amstar2_main"]["rating"])
        s_str = compact_rating(r["amstar2_strict"]["rating"])
        robis_str = f"{r['robis_domain_summary']} / {r['robis_phase3']}"
        reasons_str = r["reasons"].replace(";", ",")
        cite_str = f"\\citet{{{r['bib_key']}}}"
        lines.append(
            f"{cite_str} & {reasons_str} & {short_cell(r['i2_protocol'])} & {short_cell(r['i4_search'])} & "
            f"{short_cell(r['i7_excluded_list'])} & {short_cell(r['i9_rob_tool'])} & "
            f"{short_cell(r['i11_stat_methods'])} & {short_cell(r['i13_rob_interp'])} & "
            f"{short_cell(r['i15_pub_bias'])} & {robis_str} & {s_main} / {s_str} \\\\"
        )
    lines.extend([
        r"\bottomrule",
        r"\end{tabular}}",
        r"\vspace{3pt}\caption{\textbf{Expanded single-rater AMSTAR-2 critical-domain and ROBIS (D1--D4 plus preliminary Phase~3) audit of 35 core and domain-anchor cited systematic reviews and meta-analyses with verified open-access or PubMed Central full text across all ten failure explanations (R1--R10).} "
        f"An additional {n_pending} cited core reviews (12 paywalled; 1 PDF-only PMC deposit \\citealp{{Vittengl2007Relapse}}) remain strictly coded \\emph{{Pending Full Text}} rather than scored from abstracts (35 of 48 [72.9\\%] full-text verified). "
        r"AMSTAR-2 critical domains \citep{shea2017amstar2}: I2 = a priori protocol; I4 = search (\emph{Part.} = Partial Yes, $\ge 2$ databases; \emph{No} = single database); I7 = study-level excluded list (\emph{No*} = PRISMA counts/flowchart only; \emph{Supp*} = main text explicitly cites excluded-study supplement, credited in main and unmet in strict); I9 = primary-study RoB (\emph{Part.} = $\le 4$-criterion subset or observational checklist); I11 = synthesis (\emph{NoMA} = narrative synthesis without meta-analysis, not a critical flaw); I13 = RoB in interpretation; I15 = publication bias. "
        r"\textsuperscript{$\dagger$}Umbrella overviews (\citealp{gosling2025umbrella,leichsenring2022umbrella}). "
        f"ROBIS reports worst-domain D1--D4 concern alongside single-rater preliminary Phase~3 overall risk of bias \\citep{{whiting2016robis}}. Primary-study Corrected Covered Area \\citep{{pieper2014cca}} is {dep_cca_pct:.2f}\\% (Very High) across open depression efficacy/response/deterioration trial tables and {anx_cca_pct:.2f}\\% (High) across six anxiety/transdiagnostic syntheses.}}\\label{{tab:amstar2}}",
        r"\end{table}",
    ])
    OUT_TEX.write_text("\n".join(lines) + "\n")


def main() -> None:
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    bib_dois = load_bib_dois()
    with CSV_PATH.open() as f:
        rows = list(csv.DictReader(f))

    records: list[dict[str, Any]] = []
    main_counts = collections.Counter()
    strict_counts = collections.Counter()
    robis_dom_counts = collections.Counter()
    robis_ph3_counts = collections.Counter()
    access_counts = collections.Counter()
    reason_counts_all = collections.Counter()
    reason_counts_ft = collections.Counter()

    for row in rows:
        k = row["bib_key"]
        assert k in bib_dois, f"Missing BibTeX key: {k}"
        assert bib_dois[k] == row["doi"].strip().lower(), f"DOI mismatch for {k}: bib={bib_dois[k]} vs csv={row['doi']}"
        access_counts[row["access_level"]] += 1
        for rcode in row["reasons"].split(";"):
            rcode = rcode.strip()
            if rcode:
                reason_counts_all[rcode] += 1
                if row["access_level"] == "FULL_TEXT_VERIFIED":
                    reason_counts_ft[rcode] += 1

        a_main = score_amstar2(row, strict_supp=False)
        a_strict = score_amstar2(row, strict_supp=True)
        robis_dom = score_robis_domains(row)
        robis_ph3 = row["robis_phase3"].strip() if row["access_level"] == "FULL_TEXT_VERIFIED" else "Pending Full Text"

        main_counts[a_main["rating"]] += 1
        strict_counts[a_strict["rating"]] += 1
        robis_dom_counts[robis_dom] += 1
        robis_ph3_counts[robis_ph3] += 1

        rec = dict(row)
        rec["amstar2_main"] = a_main
        rec["amstar2_strict"] = a_strict
        rec["robis_domain_summary"] = robis_dom
        records.append(rec)

    cca_res = build_cca_audit()
    write_latex_table(records, cca_res)

    ft_records = [r for r in records if r["access_level"] == "FULL_TEXT_VERIFIED"]
    summary = {
        "experiment": "09_oa_amstar2_robis_r1_r10_and_cca_overlap_start_29Dec2026",
        "total_tracked_reviews": len(records),
        "full_text_total": len(ft_records),
        "full_text_pct": round(100.0 * len(ft_records) / len(records), 1),
        "reasons_covered_full_text_count": sum(1 for r in ALL_REASONS if reason_counts_ft[r] > 0),
        "access_counts": dict(sorted(access_counts.items())),
        "reason_coverage_all_48": {r: reason_counts_all[r] for r in ALL_REASONS},
        "reason_coverage_full_text_35": {r: reason_counts_ft[r] for r in ALL_REASONS},
        "full_text_protocol_registered_count": sum(1 for r in ft_records if r["i2_protocol"] == "Yes"),
        "full_text_excluded_list_main_count": sum(
            1 for r in ft_records if r["i7_excluded_list"] in ("Yes", "Yes_In_Supp")
        ),
        "full_text_excluded_list_strict_in_pdf_count": sum(
            1 for r in ft_records if r["i7_excluded_list"] == "Yes"
        ),
        "amstar2_main_counts": dict(sorted(main_counts.items())),
        "amstar2_strict_counts": dict(sorted(strict_counts.items())),
        "robis_domain_summary_counts": dict(sorted(robis_dom_counts.items())),
        "robis_phase3_counts": dict(sorted(robis_ph3_counts.items())),
        "cca_primary_study_overlap": cca_res,
        "reviews": records,
    }
    OUT_JSON.write_text(json.dumps(summary, indent=2) + "\n")

    print("=== EXPERIMENT 09 EXPANDED AMSTAR-2 / ROBIS (PHASE 3) & CCA SUMMARY ===")
    print(f"Full-text verified: {summary['full_text_total']} / {summary['total_tracked_reviews']} ({summary['full_text_pct']}%)")
    print(f"Reasons R1-R10 covered by FT reviews: {summary['reasons_covered_full_text_count']} / 10 -> {summary['reason_coverage_full_text_35']}")
    print("Protocol registered (I2=Yes):", f"{summary['full_text_protocol_registered_count']} / {summary['full_text_total']}")
    print("Excluded-study list (I7 main / strict):", f"{summary['full_text_excluded_list_main_count']} / {summary['full_text_excluded_list_strict_in_pdf_count']} of {summary['full_text_total']}")
    print("AMSTAR-2 (main):", summary["amstar2_main_counts"])
    print("AMSTAR-2 (strict):", summary["amstar2_strict_counts"])
    print("ROBIS Phase 3:", summary["robis_phase3_counts"])
    print("CCA Depression 3-source:", summary["cca_primary_study_overlap"]["depression_cbt_3source_cluster"]["cca_pct"], "%",
          summary["cca_primary_study_overlap"]["depression_cbt_3source_cluster"]["pieper_band"])
    print("CCA Depression Efficacy vs Response 2-way:", summary["cca_primary_study_overlap"]["depression_efficacy_vs_response_2way"]["cca_pct"], "%")
    print("CCA Anxiety/Transdiag 6-source:", summary["cca_primary_study_overlap"]["anxiety_transdiagnostic_6source_cluster"]["cca_pct"], "%",
          summary["cca_primary_study_overlap"]["anxiety_transdiagnostic_6source_cluster"]["pieper_band"])


if __name__ == "__main__":
    main()
