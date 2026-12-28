#!/usr/bin/env python3
"""Experiment 08: Reproducible Preliminary AMSTAR-2 & ROBIS Domain Audit.

Reads data/core_meta_analyses_amstar2_robis.csv, verifies every bib_key and DOI
against deep-research/references.bib, applies Shea et al. (2017) AMSTAR-2
critical-domain rules (supporting Yes, Partial_Yes, No, and N_A_Umbrella for
umbrella overviews) and Whiting et al. (2016) preliminary ROBIS domain summary
(D1-D4; Low / Unclear / High, without claiming completed ROBIS Phase 3), and
exports:
  - results/amstar2_robis_summary.json
  - latex/tables/tab_amstar2_robis.tex

Strict honesty rules:
  - Reviews with ABSTRACT_ONLY_PAYWALLED or RETRIEVAL_STUB_PMC access are never
    scored from abstracts; all domains remain UA / Pending Full Text.
  - Under Shea et al. (2017), Partial_Yes satisfies the minimum threshold and
    does NOT count as a critical flaw; only No / No_Counts_Only counts as a
    critical flaw (and Yes_In_Supp is credited only where the main text
    explicitly names a supplement containing excluded studies, with a strict
    sensitivity requiring direct supplement archive verification).
  - Domain coverage across R1-R10 is reported explicitly (R7 and R8 have 0
    meta-analyses in this 24-review core subset; 8/10 full-text reviews cover R3).
"""

from __future__ import annotations

import collections
import csv
import json
import re
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[3]
EXP_DIR = Path(__file__).resolve().parents[1]
CSV_PATH = EXP_DIR / "data" / "core_meta_analyses_amstar2_robis.csv"
OUT_JSON = EXP_DIR / "results" / "amstar2_robis_summary.json"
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


def load_bib_dois() -> dict[str, str]:
    text = (REPO / "deep-research" / "references.bib").read_text()
    out: dict[str, str] = {}
    for m in re.finditer(r"^@\w+\{([^,]+),\n(.*?)^\}\s*$", text, re.M | re.S):
        k, body = m.groups()
        fields = dict(re.findall(r"^\s+(\w+)\s*=\s*\{(.*)\},?\s*$", body, re.M))
        out[k] = fields.get("doi", "").strip().lower()
    return out


def score_amstar2(row: dict[str, str], strict_supp: bool = False) -> dict[str, Any]:
    """Compute preliminary AMSTAR-2 critical-domain flaw count (Shea et al., 2017).

    Non-critical items (9 items) are not exhaustively scored; 0 critical flaws is
    reported conservatively as 'High/Moderate (0 critical flaws)'. Umbrella
    overviews are flagged explicitly because AMSTAR-2 targets primary-study SRs.
    """
    if row["access_level"] != "FULL_TEXT_VERIFIED":
        return {"critical_flaws": None, "flawed_domains": [], "rating": "Pending Full Text"}

    flaws = []
    for d in CRITICAL_DOMAINS:
        val = row[d].strip()
        if val in ("Yes", "Partial_Yes", "N_A_Umbrella"):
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
        rating = f"{rating} [Umbrella N/A on I9/I15]"
    return {"critical_flaws": n_flaws, "flawed_domains": flaws, "rating": rating}


def score_robis_prelim_domains(row: dict[str, str]) -> str:
    """Preliminary ROBIS domain summary (D1-D4 only; full Phase 3 awaits dual appraisal)."""
    if row["access_level"] != "FULL_TEXT_VERIFIED":
        return "Pending Full Text"
    vals = [row[d].strip() for d in ROBIS_DOMAINS]
    if "High" in vals:
        return "High"
    if "Unclear" in vals:
        return "Unclear"
    return "Low"


def short_cell(val: str) -> str:
    mapping = {
        "Yes": "Yes",
        "Partial_Yes": "Part.",
        "Yes_In_Supp": "Supp*",
        "No": "No",
        "No_Counts_Only": "No*",
        "N_A_Umbrella": "N/A\\textsuperscript{$\\dagger$}",
        "Low": "Low",
        "Unclear": "Unclear",
        "High": "High",
        "UA": "--",
    }
    return mapping.get(val, val)


def compact_rating(rating: str) -> str:
    r = rating.replace(" [Umbrella N/A on I9/I15]", "\\textsuperscript{$\\dagger$}")
    r = r.replace("High/Moderate (0 critical flaws)", "High/Mod")
    r = r.replace("Low (1 critical flaw)", "Low")
    r = r.replace("Critically Low (2 critical flaws)", "Crit. Low")
    return r


def write_latex_table(records: list[dict[str, Any]]) -> None:
    OUT_TEX.parent.mkdir(parents=True, exist_ok=True)
    ft = [r for r in records if r["access_level"] == "FULL_TEXT_VERIFIED"]
    lines = [
        r"\begin{table}[!tp]",
        r"\centering\scriptsize",
        r"\setlength{\tabcolsep}{3.0pt}",
        r"\renewcommand{\arraystretch}{1.12}",
        r"\resizebox{\textwidth}{!}{%",
        r"\begin{tabular}{@{}lccccccccl@{}}",
        r"\toprule",
        r"Review & I2 & I4 & I7 & I9 & I11 & I13 & I15 & ROBIS (D1--D4) & AMSTAR-2 (main / strict) \\ \midrule",
    ]
    for r in ft:
        s_main = compact_rating(r["amstar2_main"]["rating"])
        s_str = compact_rating(r["amstar2_strict"]["rating"])
        robis = r["robis_prelim_domain_summary"]
        cite_str = f"\\citet{{{r['bib_key']}}}"
        row_str = (
            f"{cite_str} & {short_cell(r['i2_protocol'])} & {short_cell(r['i4_search'])} & "
            f"{short_cell(r['i7_excluded_list'])} & {short_cell(r['i9_rob_tool'])} & "
            f"{short_cell(r['i11_stat_methods'])} & {short_cell(r['i13_rob_interp'])} & "
            f"{short_cell(r['i15_pub_bias'])} & {robis} & {s_main} / {s_str} \\\\"
        )
        lines.append(row_str)
    lines.extend([
        r"\bottomrule",
        r"\end{tabular}}",
        r"\vspace{4pt}\caption{\textbf{Preliminary single-rater AMSTAR-2 critical-domain and ROBIS domain (D1--D4) audit of the 10 core cited meta-analyses with retrieved open-access or PubMed Central full text.} "
        r"Fourteen additional core reviews (13 paywalled; 1 PMC stub \citealp{Vittengl2007Relapse}) remain \emph{Pending Full-Text Appraisal} rather than scored from abstracts; 8 of the 10 full-text reviews cover R3, and this 24-review audit omits R7 and R8. "
        r"AMSTAR-2 critical domains \citep{shea2017amstar2}: I2 = registered protocol; I4 = search (\emph{Part.} = Partial Yes, not a critical flaw); I7 = study-level excluded list (No* = PRISMA counts/flowchart only; Supp* = text explicitly cites excluded-study supplement, counted as met in main and unmet in strict); I9 = primary-study RoB (\emph{Part.} = 4-criterion Cochrane subset); I11 = synthesis; I13 = RoB in interpretation; I15 = publication bias. "
        r"\textsuperscript{$\dagger$}\citet{leichsenring2022umbrella} is an umbrella overview of 102 meta-analyses rather than a primary-trial meta-analysis, so primary-trial I9/I15 criteria do not directly apply. "
        r"ROBIS (D1--D4) reports preliminary domain concerns (D1 rated \emph{Unclear} where no protocol was registered) rather than completed Phase~3 judgments \citep{whiting2016robis}.}\label{tab:amstar2}",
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
    robis_counts = collections.Counter()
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
        robis = score_robis_prelim_domains(row)

        main_counts[a_main["rating"]] += 1
        strict_counts[a_strict["rating"]] += 1
        robis_counts[robis] += 1

        rec = dict(row)
        rec["amstar2_main"] = a_main
        rec["amstar2_strict"] = a_strict
        rec["robis_prelim_domain_summary"] = robis
        records.append(rec)

    summary = {
        "experiment": "08_prisma_prior_protocol_and_amstar2_robis_audit_start_28Dec2026",
        "total_core_reviews": len(records),
        "access_counts": dict(sorted(access_counts.items())),
        "reason_coverage_all_24": dict(sorted(reason_counts_all.items())),
        "reason_coverage_full_text_10": dict(sorted(reason_counts_ft.items())),
        "amstar2_main_counts": dict(sorted(main_counts.items())),
        "amstar2_strict_counts": dict(sorted(strict_counts.items())),
        "robis_prelim_domain_counts": dict(sorted(robis_counts.items())),
        "full_text_protocol_registered_count": sum(
            1 for r in records if r["access_level"] == "FULL_TEXT_VERIFIED" and r["i2_protocol"] == "Yes"
        ),
        "full_text_total": access_counts["FULL_TEXT_VERIFIED"],
        "reviews": records,
    }
    OUT_JSON.write_text(json.dumps(summary, indent=2) + "\n")
    write_latex_table(records)

    print("=== EXPERIMENT 08 AMSTAR-2 / ROBIS AUDIT SUMMARY (POST DUAL-QA FIXES) ===")
    print(f"Total core reviews: {summary['total_core_reviews']}")
    print("Access counts:", summary["access_counts"])
    print("Reason coverage (24):", summary["reason_coverage_all_24"])
    print("Reason coverage (10 FT):", summary["reason_coverage_full_text_10"])
    print("Full-text protocol registered (I2=Yes):", f"{summary['full_text_protocol_registered_count']} / {summary['full_text_total']}")
    print("AMSTAR-2 (main):", summary["amstar2_main_counts"])
    print("AMSTAR-2 (strict):", summary["amstar2_strict_counts"])
    print("ROBIS prelim domains (D1-D4):", summary["robis_prelim_domain_counts"])


if __name__ == "__main__":
    main()
