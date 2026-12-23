#!/usr/bin/env python3
"""PubMed (NCBI E-utilities) counts for the R7 autism/ADHD slices A1-A4, run 2026-12-23.

Translates the Europe PMC slices in ../r7-autism-2026-10-24/q.py to PubMed syntax
([tiab] for TITLE_ABS, [pt] for PUB_TYPE, [dp] date range ending on the run date).
Writes one raw esearch JSON per slice, one esummary JSON for the union of returned ids,
and receipt.json beside this script. No credentials required; counts are hits at run
time, not unique records, and no screening happens here.
"""
import datetime, json, time, urllib.parse, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ESEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
ESUMMARY = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
UA = {"User-Agent": "meta-review-cbt/0.2 (research search counts)"}
RETRMAX = 100

CBT = '("cognitive behavioral therap*"[tiab] OR "cognitive behavioural therap*"[tiab] OR "cognitive behavior therap*"[tiab] OR "cognitive behaviour therap*"[tiab] OR CBT[tiab])'
AUT = '(autis*[tiab] OR Asperger*[tiab])'
DATE = '("1900/01/01"[dp] : "2026/12/23"[dp])'
QUERIES = {
 "A1_autism_adult_trials": f'{AUT} AND adult*[tiab] AND {CBT} AND (randomi*[tiab] OR randomly[tiab] OR "randomized controlled trial"[pt]) AND {DATE}',
 "A2_autism_cbt_reviews": f'{AUT} AND {CBT} AND ("meta-analysis"[tiab] OR "systematic review"[tiab]) AND {DATE}',
 "A3_autism_cbt_moderator": f'{AUT} AND {CBT} AND (moderat*[tiab] OR predict*[tiab] OR "individual participant data"[tiab] OR "treatment response"[tiab]) AND {DATE}',
 "A4_adhd_anxiety_adult_moderator": f'(ADHD[tiab] OR "attention deficit"[tiab]) AND anxiety[tiab] AND adult*[tiab] AND {CBT} AND (moderat*[tiab] OR predict*[tiab] OR comorbid*[tiab]) AND {DATE}',
}

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as response:
        return response.read()

def main():
    counts, ids = {}, {}
    for name, q in QUERIES.items():
        url = ESEARCH + "?" + urllib.parse.urlencode({
            "db": "pubmed", "term": q, "retmode": "json", "retmax": RETRMAX})
        body, err = None, None
        for attempt in (1, 2, 3):
            try:
                body = get(url)
                break
            except Exception as e:
                err = e
                time.sleep(2 * attempt)
        if body is None:
            raise SystemExit(f"{name}: ERROR {err}")
        (HERE / f"{name}.json").write_bytes(body)
        result = json.loads(body)["esearchresult"]
        if "count" not in result or "querytranslation" not in result:
            raise SystemExit(f"{name}: unexpected esearch response")
        counts[name] = int(result["count"])
        ids[name] = result.get("idlist", [])
        print(name, counts[name], f"(idlist {len(ids[name])})", flush=True)
        time.sleep(0.4)
    all_ids = sorted({i for v in ids.values() for i in v}, key=int)
    if all_ids:
        url = ESUMMARY + "?" + urllib.parse.urlencode({
            "db": "pubmed", "id": ",".join(all_ids), "retmode": "json"})
        (HERE / "esummary_union.json").write_bytes(get(url))
        time.sleep(0.4)
    receipt = {
        "endpoint": "NCBI E-utilities esearch/esummary, db=pubmed",
        "run_date": "2026-12-23",
        "retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "translation_note": ("Europe PMC TITLE_ABS -> [tiab]; PUB_TYPE -> [pt]; "
            "FIRST_PDATE range -> [dp] range ending 2026/12/23 (the run date). "
            "A2 keeps title/abstract review terms only, as in the Europe PMC original. "
            "idlist is truncated at retmax=" + str(RETRMAX) + " per slice; count is the full hit count."),
        "queries": QUERIES,
        "counts": counts,
        "ids": ids,
        "counts_are_eligible_studies": False,
    }
    (HERE / "receipt.json").write_text(json.dumps(receipt, indent=1) + "\n")

if __name__ == "__main__":
    main()
