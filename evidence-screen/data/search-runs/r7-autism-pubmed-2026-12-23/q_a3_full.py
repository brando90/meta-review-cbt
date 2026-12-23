#!/usr/bin/env python3
"""Supplementary fetch, 2026-12-23: full PubMed idlist for slice A3 (retmax=500).

The original run (q.py) used retmax=100 and A3 returned 111 hits, so 11 ids were
truncated off and the Europe PMC overlap for A3 could only be bounded below.
This fetches the complete idlist with the identical query (read from receipt.json)
to settle the overlap. Writes A3_full_idlist.json beside this script; the original
receipts are not modified.
"""
import json, urllib.parse, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECEIPT = json.loads((HERE / "receipt.json").read_text())
Q = RECEIPT["queries"]["A3_autism_cbt_moderator"]
url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?" + urllib.parse.urlencode({
    "db": "pubmed", "term": Q, "retmode": "json", "retmax": 500})
req = urllib.request.Request(url, headers={"User-Agent": "meta-review-cbt/0.2 (research search counts)"})
body = urllib.request.urlopen(req, timeout=60).read()
(HERE / "A3_full_idlist.json").write_bytes(body)
result = json.loads(body)["esearchresult"]
print("count", result["count"], "idlist", len(result.get("idlist", [])))
