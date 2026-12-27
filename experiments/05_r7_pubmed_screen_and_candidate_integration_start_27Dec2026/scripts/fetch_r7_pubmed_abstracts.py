#!/usr/bin/env python3
"""Fetch PubMed abstracts for PubMed-only R7 records (slices A1, A3, A4).

Reads the committed 2026-10-24 Europe PMC search results and the 2026-12-23
PubMed search results (using A3_full_idlist.json for A3), computes the exact
PubMed-only PMID sets per slice, and fetches XML abstracts via NCBI E-utilities
efetch.fcgi.
"""
from __future__ import annotations

import csv
import json
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
EPMC_DIR = REPO / "evidence-screen/data/search-runs/r7-autism-2026-10-24"
PM_DIR = REPO / "evidence-screen/data/search-runs/r7-autism-pubmed-2026-12-23"
OUT_DIR = Path(__file__).resolve().parents[1] / "data"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "meta-review-cbt/0.3 (academic critical review screening)"}

SLICES = {
    "A1": ("A1_autism_adult_trials.json", "A1_autism_adult_trials.json"),
    "A3": ("A3_autism_cbt_moderator.json", "A3_full_idlist.json"),
    "A4": ("A4_adhd_anxiety_adult_moderator.json", "A4_adhd_anxiety_adult_moderator.json"),
}


def load_epmc_med_ids(path: Path) -> set[str]:
    data = json.loads(path.read_text())
    results = data.get("resultList", {}).get("result", [])
    return {str(r["id"]) for r in results if r.get("source") == "MED" and r.get("id")}


def load_pm_ids(path: Path) -> list[str]:
    data = json.loads(path.read_text())
    return [str(x) for x in data.get("esearchresult", {}).get("idlist", [])]


def fetch_pubmed_xml(pmids: list[str]) -> str:
    params = urllib.parse.urlencode({
        "db": "pubmed",
        "id": ",".join(pmids),
        "retmode": "xml",
    })
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?{params}"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8", errors="replace")


def parse_articles(xml_text: str) -> dict[str, dict]:
    root = ET.fromstring(xml_text)
    parsed: dict[str, dict] = {}
    for art in root.findall(".//PubmedArticle"):
        pmid_el = art.find(".//MedlineCitation/PMID")
        if pmid_el is None or not pmid_el.text:
            continue
        pmid = pmid_el.text.strip()
        title_el = art.find(".//ArticleTitle")
        title = "".join(title_el.itertext()).strip() if title_el is not None else ""
        journal_el = art.find(".//Journal/Title")
        journal = journal_el.text.strip() if journal_el is not None and journal_el.text else ""
        year_el = art.find(".//Journal/JournalIssue/PubDate/Year")
        if year_el is None or not year_el.text:
            year_el = art.find(".//Journal/JournalIssue/PubDate/MedlineDate")
        year = year_el.text.strip()[:4] if year_el is not None and year_el.text else ""

        authors = []
        for au in art.findall(".//AuthorList/Author"):
            last = au.findtext("LastName") or au.findtext("CollectiveName") or ""
            init = au.findtext("Initials") or ""
            if last:
                authors.append(f"{last} {init}".strip())

        pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
        doi = ""
        for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
            if aid.attrib.get("IdType") == "doi" and aid.text:
                doi = aid.text.strip()
                break

        abs_parts = []
        for ab in art.findall(".//Abstract/AbstractText"):
            label = ab.attrib.get("Label")
            txt = "".join(ab.itertext()).strip()
            if txt:
                abs_parts.append(f"{label}: {txt}" if label else txt)
        abstract = "\n".join(abs_parts)

        parsed[pmid] = {
            "pmid": pmid,
            "doi": doi,
            "year": year,
            "first_author": authors[0] if authors else "",
            "authors": authors,
            "journal": journal,
            "pub_types": pub_types,
            "title": title,
            "abstract": abstract,
        }
    return parsed


def main() -> None:
    slice_pm_only: dict[str, list[str]] = {}
    pmid_to_slices: dict[str, list[str]] = {}
    counts = {}

    for sl, (epmc_file, pm_file) in SLICES.items():
        epmc_ids = load_epmc_med_ids(EPMC_DIR / epmc_file)
        pm_ids = load_pm_ids(PM_DIR / pm_file)
        pm_only = [pid for pid in pm_ids if pid not in epmc_ids]
        slice_pm_only[sl] = pm_only
        counts[sl] = {
            "epmc_med_ids": len(epmc_ids),
            "pubmed_ids": len(pm_ids),
            "pubmed_only": len(pm_only),
        }
        for pid in pm_only:
            pmid_to_slices.setdefault(pid, []).append(sl)

    union_pmids = sorted(pmid_to_slices.keys(), key=int)
    print(f"Slice counts: {json.dumps(counts)}")
    print(f"Unique PubMed-only PMIDs across A1/A3/A4: {len(union_pmids)}")

    records: dict[str, dict] = {}
    raw_chunks = []
    batch_size = 45
    for i in range(0, len(union_pmids), batch_size):
        batch = union_pmids[i:i + batch_size]
        xml_text = fetch_pubmed_xml(batch)
        raw_chunks.append(xml_text)
        records.update(parse_articles(xml_text))
        if i + batch_size < len(union_pmids):
            time.sleep(0.5)

    (OUT_DIR / "r7_pubmed_only_raw_batches.json").write_text(
        json.dumps({"batches": raw_chunks}, indent=2)
    )

    ordered = []
    for pid in union_pmids:
        rec = records.get(pid, {"pmid": pid, "missing": True})
        rec["slices"] = pmid_to_slices[pid]
        ordered.append(rec)

    receipt = {
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "counts": counts,
        "unique_pubmed_only_pmids": len(union_pmids),
        "parsed_records": len(records),
        "missing_pmids": [p for p in union_pmids if p not in records],
    }
    (OUT_DIR / "r7_pubmed_only_receipt.json").write_text(json.dumps(receipt, indent=2))
    (OUT_DIR / "r7_pubmed_only_records.json").write_text(json.dumps(ordered, indent=2))

    with (OUT_DIR / "r7_pubmed_only_summary.tsv").open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["pmid", "slices", "year", "first_author", "doi", "pub_types", "title", "has_abstract"])
        for r in ordered:
            w.writerow([
                r["pmid"],
                ",".join(r["slices"]),
                r.get("year", ""),
                r.get("first_author", ""),
                r.get("doi", ""),
                "; ".join(r.get("pub_types", [])),
                r.get("title", ""),
                "yes" if r.get("abstract") else "no",
            ])

    print("Saved receipt:", json.dumps(receipt))


if __name__ == "__main__":
    main()
