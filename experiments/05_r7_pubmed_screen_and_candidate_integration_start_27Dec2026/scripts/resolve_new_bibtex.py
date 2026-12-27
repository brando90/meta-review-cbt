#!/usr/bin/env python3
"""Resolve Crossref metadata for the 13 newly screened candidates and format BibTeX."""
from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
OUT_DIR = Path(__file__).resolve().parents[1] / "data"
HEADERS = {"User-Agent": "meta-review-cbt/0.3 (mailto:brando9@stanford.edu)"}

NEW_DOIS = [
    ("matsumoto2024components", "10.1136/bmjment-2024-301303"),
    ("ngcordell2025adhd", "10.1111/jcpp.70010"),
    ("roberts2025adapted", "10.1177/13591045251314906"),
    ("roisenberg2026extinction", "10.1002/aur.70268"),
    ("roisenberg2025camouflaging", "10.1002/aur.70103"),
    ("jensen2016rater", "10.1007/s12402-016-0188-3"),
    ("li2024durability", "10.1177/10870547231214969"),
    ("sobolak2026acceptability", "10.1177/10870547261494991"),
    ("liu2023internalizing", "10.1111/papt.12455"),
    ("elalaoui2015adherence", "10.1371/journal.pone.0124258"),
    ("backman2025pgs", "10.1007/s44192-025-00213-6"),
    ("spaargaren2026isleep", "10.1093/sleep/zsag199"),
    ("kuroda2022autism", "10.1371/journal.pone.0277398"),
]


def clean_tex(s: str) -> str:
    s = re.sub(r"<[^>]+>", "", s or "")
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("&", r"\&")
    return s


def main() -> None:
    bib_text = (REPO / "deep-research/references.bib").read_text().lower()
    out = []
    bib_blocks = []
    for key, doi in NEW_DOIS:
        already = doi.lower() in bib_text or ("{" + key.lower() + ",") in bib_text
        url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
        req = urllib.request.Request(url, headers=HEADERS)
        m = json.loads(urllib.request.urlopen(req, timeout=30).read().decode("utf-8"))["message"]
        title = clean_tex((m.get("title") or [""])[0])
        authors = []
        for a in m.get("author", []):
            fam = a.get("family", "").strip()
            giv = a.get("given", "").strip()
            if fam and giv:
                authors.append(f"{fam}, {giv}")
            elif fam:
                authors.append(fam)
        journal = clean_tex((m.get("container-title") or [""])[0])
        vol = str(m.get("volume", "")).strip()
        issue = str(m.get("issue", "")).strip()
        page = str(m.get("page", "")).strip()
        yr = ""
        for field in ("published-print", "published", "published-online"):
            dp = m.get(field, {}).get("date-parts")
            if dp and dp[0] and dp[0][0]:
                yr = str(dp[0][0])
                break
        rec = {
            "key": key,
            "doi": m.get("DOI", doi),
            "already_in_bib": already,
            "year": yr,
            "journal": journal,
            "volume": vol,
            "issue": issue,
            "page": page,
            "title": title,
            "author": " and ".join(authors),
        }
        out.append(rec)
        print(f"{key} | in_bib={already} | {yr} | {journal} | {title[:70]}")

        lines = [
            f"@article{{{key},",
            f"  author = {{{rec['author']}}},",
            f"  title = {{{rec['title']}}},",
            f"  journal = {{{rec['journal']}}},",
            f"  year = {{{rec['year']}}},",
        ]
        if vol:
            lines.append(f"  volume = {{{vol}}},")
        if issue:
            lines.append(f"  number = {{{issue}}},")
        if page:
            lines.append(f"  pages = {{{page}}},")
        lines.append(f"  doi = {{{rec['doi']}}},")
        lines.append("}")
        bib_blocks.append("\n".join(lines))
        time.sleep(0.2)

    (OUT_DIR / "verified_new_bibtex.json").write_text(json.dumps(out, indent=2))
    (OUT_DIR / "verified_new_entries.bib").write_text("\n\n".join(bib_blocks) + "\n")
    print("Wrote", len(out), "entries.")


if __name__ == "__main__":
    main()
