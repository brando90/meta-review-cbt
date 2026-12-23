"""Probe: does Europe PMC expand '*' inside quoted TITLE_ABS phrases? Run 2026-12-23.

Usage: python3 wildcard_probe.py > wildcard-probe-YYYY-MM-DD.tsv
Motivation: light QA (review/LIGHT_QA_2026-12-23.md) found quoted-wildcard terms in
europepmc_counts_r4_r10.py that Europe PMC does not expand. This probe records the
behavior with live counts so the query-style rule is reproducible, not folklore.
Counts are hits at run time and change daily.
"""
import datetime, json, sys, time, urllib.parse, urllib.request

API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
PROBES = [
    ("quoted wildcard", 'TITLE_ABS:"randomi*"'),
    ("unquoted wildcard", "TITLE_ABS:randomi*"),
    ("quoted wildcard phrase", 'TITLE_ABS:"adverse effect*"'),
    ("same phrase, no wildcard", 'TITLE_ABS:"adverse effect"'),
    ("quoted CBT stem (10-24 r7 style)", 'TITLE_ABS:"cognitive behavioral therap*"'),
    ("quoted mid-word stem (10-21 note)", 'TITLE_ABS:"cognitive behavio*"'),
    ("misspelled stem", "TITLE_ABS:inequalt*"),
    ("correct stem", "TITLE_ABS:inequalit*"),
]

def count(q):
    url = API + "?" + urllib.parse.urlencode({"query": q, "format": "json", "pageSize": 1, "resultType": "lite"})
    req = urllib.request.Request(url, headers={"User-Agent": "meta-review-cbt/0.1 (research search counts)"})
    data = json.load(urllib.request.urlopen(req, timeout=60))
    hits = data.get("hitCount")
    return hits if type(hits) is int else "ERROR"

print("# run date", datetime.date.today().isoformat(), file=sys.stderr)
print("probe\tquery\thits")
for label, q in PROBES:
    print(f"{label}\t{q}\t{count(q)}")
    sys.stdout.flush()
    time.sleep(0.4)
