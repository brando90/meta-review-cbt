#!/usr/bin/env python3
"""Verify Crossref metadata, fetch abstracts, and check protocol follow-ups.

Checks:
1. The 7 already-triaged high-value candidates from D2/E1 (10-25) and R7 (10-24).
2. Protocol follow-up searches for Hamatani et al. (2023) ADHD component NMA and
   Kuroda et al. (2013) autistic-adult group CBT trial.
"""
from __future__ import annotations

import json
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parents[1] / "data"
OUT_DIR.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "meta-review-cbt/0.3 (mailto:brando9@stanford.edu)"}

CANDIDATES = [
    ("ngcordell2025adhd", "10.1111/jcpp.70010"),
    ("roberts2025adapted", "10.1177/13591045251314906"),
    ("roisenberg2026extinction", "10.1002/aur.70268"),
    ("jensen2016rater", "10.1007/s12402-016-0188-3"),
    ("li2024durability", "10.1177/10870547231214969"),
    ("sobolak2026acceptability", "10.1177/10870547261494991"),
    ("liu2023internalizing", "10.1111/papt.12455"),
]


def get_json(url: str) -> dict:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def fetch_crossref(doi: str) -> dict:
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
    m = get_json(url)["message"]
    authors = [
        {"given": a.get("given", ""), "family": a.get("family", "")}
        for a in m.get("author", [])
    ]
    return {
        "doi": m.get("DOI", doi),
        "title": m.get("title", []),
        "authors": authors,
        "journal": (m.get("container-title") or [""])[0],
        "volume": m.get("volume", ""),
        "issue": m.get("issue", ""),
        "page": m.get("page", ""),
        "published": m.get("published", {}).get("date-parts"),
        "published_print": m.get("published-print", {}).get("date-parts"),
        "published_online": m.get("published-online", {}).get("date-parts"),
        "is_referenced_by_count": m.get("is-referenced-by-count", 0),
    }


def fetch_epmc(doi: str) -> dict:
    q = urllib.parse.urlencode({"query": f'DOI:"{doi}"', "resultType": "core", "format": "json"})
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{q}"
    data = get_json(url)
    res = data.get("resultList", {}).get("result", [])
    if not res:
        return {"found": False}
    r = res[0]
    return {
        "found": True,
        "pmid": r.get("pmid", ""),
        "pmcid": r.get("pmcid", ""),
        "isOpenAccess": r.get("isOpenAccess", ""),
        "pubYear": r.get("pubYear", ""),
        "title": r.get("title", ""),
        "abstractText": r.get("abstractText", ""),
    }


def search_epmc(query: str, page_size: int = 10) -> list[dict]:
    q = urllib.parse.urlencode({"query": query, "resultType": "core", "format": "json", "pageSize": page_size})
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{q}"
    data = get_json(url)
    out = []
    for r in data.get("resultList", {}).get("result", []):
        out.append({
            "pmid": r.get("pmid", ""),
            "doi": r.get("doi", ""),
            "year": r.get("pubYear", ""),
            "authorString": r.get("authorString", ""),
            "journal": r.get("journalTitle", ""),
            "title": r.get("title", ""),
            "abstractText": r.get("abstractText", ""),
        })
    return out


def main() -> None:
    cand_results = []
    for key, doi in CANDIDATES:
        cr = fetch_crossref(doi)
        epmc = fetch_epmc(doi)
        cand_results.append({"key": key, "crossref": cr, "europepmc": epmc})
        time.sleep(0.3)

    followups = {
        "hamatani_adhd_cnma": {
            "protocol_doi": "10.1136/bmjopen-2022-068547",
            "protocol_crossref": fetch_crossref("10.1136/bmjopen-2022-068547"),
            "epmc_author_search": search_epmc('AUTH:"Hamatani" AND TITLE_ABS:(ADHD OR "attention deficit")'),
            "epmc_cnma_adhd_search": search_epmc('TITLE_ABS:"component network meta-analysis" AND TITLE_ABS:(ADHD OR "attention deficit")'),
        },
        "kuroda_autism_group_cbt": {
            "protocol_doi": "10.1186/1745-6215-14-231",
            "protocol_crossref": fetch_crossref("10.1186/1745-6215-14-231"),
            "epmc_author_search": search_epmc('AUTH:"Kuroda" AND TITLE_ABS:autis* AND TITLE_ABS:(CBT OR "cognitive behavioral" OR "cognitive behavioural" OR "emotion regulation")'),
        },
    }

    payload = {
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "candidates": cand_results,
        "protocol_followups": followups,
    }
    (OUT_DIR / "candidates_and_protocols.json").write_text(json.dumps(payload, indent=2))
    print(f"Verified {len(cand_results)} candidates.")
    for c in cand_results:
        print(f"  {c['key']}: CR_title={c['crossref']['title'][0][:70]!r} | OA={c['europepmc'].get('isOpenAccess')} | abs_len={len(c['europepmc'].get('abstractText') or '')}")
    print("Hamatani author hits:", len(followups["hamatani_adhd_cnma"]["epmc_author_search"]))
    print("CNMA ADHD hits:", len(followups["hamatani_adhd_cnma"]["epmc_cnma_adhd_search"]))
    print("Kuroda author hits:", len(followups["kuroda_autism_group_cbt"]["epmc_author_search"]))


if __name__ == "__main__":
    main()
