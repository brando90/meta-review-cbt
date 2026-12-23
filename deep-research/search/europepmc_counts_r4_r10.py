"""Reproducible Europe PMC hit counts for reasons R4-R10 (review/open_questions.md item 9).

Usage: python3 europepmc_counts_r4_r10.py > counts-r4-r10-YYYY-MM-DD.tsv
Counts are hits at run time (Europe PMC changes daily); the run date is printed to stderr.
No screening happens here: this documents search yield for each reason R4-R10, complementing
the ten A1-E1 slices in europepmc_counts.py. These slices are not yet incorporated into
../protocol.md; they are yield logs, the first step of a PRISMA-style umbrella search.

Query-style rule (verified 2026-12-23, see wildcard_probe.py and review/LIGHT_QA_2026-12-23.md):
Europe PMC does NOT expand '*' inside double-quoted phrases, so quoted terms must spell out
singular/plural variants; unquoted stems (TITLE_ABS:harm*) do expand.
"""
import datetime, json, sys, time, urllib.parse, urllib.request

API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
CBT_TERM = '(TITLE_ABS:"cognitive behavioral therapy" OR TITLE_ABS:"cognitive behavioural therapy" OR TITLE_ABS:"cognitive-behavioral therapy" OR TITLE_ABS:"cognitive-behavioural therapy" OR TITLE_ABS:"cognitive behavior therapy" OR TITLE_ABS:CBT)'
SR = '(PUB_TYPE:"Meta-Analysis" OR PUB_TYPE:"Systematic Review" OR TITLE:"meta-analysis" OR TITLE:"systematic review" OR TITLE:"umbrella review")'
RCT = '(PUB_TYPE:"Randomized Controlled Trial" OR TITLE:"randomized" OR TITLE:"randomised")'
NONRESPONSE = '(TITLE_ABS:"non-response" OR TITLE_ABS:"non response" OR TITLE_ABS:nonrespon* OR TITLE_ABS:dropout OR TITLE_ABS:"drop out" OR TITLE_ABS:attrition OR TITLE_ABS:"treatment noncompletion")'
HARMS = '(TITLE_ABS:harm* OR TITLE_ABS:"adverse effect" OR TITLE_ABS:"adverse effects" OR TITLE_ABS:"adverse event" OR TITLE_ABS:"adverse events" OR TITLE_ABS:deterioration OR TITLE_ABS:"negative effect" OR TITLE_ABS:"negative effects" OR TITLE_ABS:"side effect" OR TITLE_ABS:"side effects")'
SLICES = {
 "R4a non-response and dropout, reviews": f'{CBT_TERM} AND {NONRESPONSE} AND {SR}',
 "R4b non-response and dropout, trials": f'{CBT_TERM} AND {NONRESPONSE} AND {RCT}',
 "R5 relapse and long-term follow-up, reviews": f'{CBT_TERM} AND (TITLE_ABS:relapse OR TITLE_ABS:recurrence OR TITLE_ABS:"long-term follow-up" OR TITLE_ABS:maintenance OR TITLE_ABS:"post-treatment follow-up") AND {SR}',
 "R6a harms and deterioration, reviews": f'{CBT_TERM} AND {HARMS} AND {SR}',
 "R6b harms and deterioration, trials": f'{CBT_TERM} AND {HARMS} AND {RCT}',
 "R7 patient-factor moderators of CBT outcome": f'{CBT_TERM} AND (TITLE_ABS:"personality disorder" OR TITLE_ABS:comorbid* OR TITLE_ABS:chronic* OR TITLE_ABS:adversity OR TITLE_ABS:neurodivergen* OR TITLE_ABS:autis*) AND (TITLE_ABS:moderat* OR TITLE_ABS:predict* OR TITLE_ABS:"treatment outcome" OR TITLE_ABS:"treatment response")',
 "R8a culture and WEIRD samples, reviews": f'{CBT_TERM} AND (TITLE_ABS:cultur* OR TITLE_ABS:WEIRD OR TITLE_ABS:"cross-cultural" OR TITLE_ABS:"low- and middle-income" OR TITLE_ABS:"developing country" OR TITLE_ABS:"developing countries") AND {SR}',
 "R8b access, waiting and deprivation, reviews": f'{CBT_TERM} AND (TITLE_ABS:"waiting list" OR TITLE_ABS:waitlist OR TITLE_ABS:"treatment access" OR TITLE_ABS:depriv* OR TITLE_ABS:"low income" OR TITLE_ABS:rural OR TITLE_ABS:inequalit*) AND {SR}',
 "R9a therapist effects and training": f'{CBT_TERM} AND (TITLE_ABS:"therapist effect" OR TITLE_ABS:"therapist effects" OR TITLE_ABS:"therapist variability" OR TITLE_ABS:"therapist variable" OR TITLE_ABS:"therapist variables" OR TITLE_ABS:"treatment drift" OR TITLE_ABS:"therapist competence" OR TITLE_ABS:"therapist training" OR TITLE_ABS:adherence) AND (TITLE_ABS:moderat* OR TITLE_ABS:predict* OR TITLE_ABS:"treatment outcome" OR TITLE_ABS:variab*)',
 "R9b dose, format and self-help, reviews": f'{CBT_TERM} AND (TITLE_ABS:dose OR TITLE_ABS:"dose-response" OR TITLE_ABS:"number of sessions" OR TITLE_ABS:"treatment format" OR TITLE_ABS:"guided self-help" OR TITLE_ABS:"internet-based" OR TITLE_ABS:telehealth) AND {SR}',
 "R10a mechanisms and mediation, reviews": f'{CBT_TERM} AND (TITLE_ABS:mediat* OR TITLE_ABS:"mechanism of change" OR TITLE_ABS:"mechanisms of change" OR TITLE_ABS:"theory of change" OR TITLE_ABS:"active ingredient" OR TITLE_ABS:"active ingredients") AND {SR}',
 "R10b common factors and alliance, reviews": f'{CBT_TERM} AND (TITLE_ABS:"common factors" OR TITLE_ABS:"nonspecific factors" OR TITLE_ABS:"non-specific factors" OR TITLE_ABS:"therapeutic alliance") AND {SR}',
}

def count(q):
    url = API + "?" + urllib.parse.urlencode({"query": q, "format": "json", "pageSize": 1, "resultType": "lite"})
    err = None
    for i in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "meta-review-cbt/0.1 (research search counts)"})
            data = json.load(urllib.request.urlopen(req, timeout=60))
            if data.get("request", {}).get("queryString") != q:
                raise ValueError("API did not echo the query exactly")
            hits = data.get("hitCount")
            if type(hits) is not int or hits < 0:
                raise ValueError("missing or invalid hitCount")
            return hits
        except Exception as e:
            err = e
            time.sleep(2 * (i + 1))
    return f"ERROR {err}"

print("# run date", datetime.date.today().isoformat(), file=sys.stderr)
print("slice\thits\tquery")
for k, q in SLICES.items():
    print(f"{k}\t{count(q)}\t{q}")
    sys.stdout.flush()
    time.sleep(0.4)
