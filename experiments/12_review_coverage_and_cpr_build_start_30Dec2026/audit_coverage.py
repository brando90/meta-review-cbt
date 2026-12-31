"""Frozen experiment 09 annotations. No new judgments or imputation."""
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / '09_oa_amstar2_robis_r1_r10_and_cca_overlap_start_29Dec2026/data/expanded_r1_r10_amstar2_robis.csv'
BLOB = '13e57932f2440bbbc412e1f3ce72d1ccf39d1ffa'
ITEMS = ('i2_protocol', 'i4_search', 'i7_excluded_list', 'i9_rob_tool',
         'i11_stat_methods', 'i13_rob_interp', 'i15_pub_bias')
DOMAINS = ('robis_d1', 'robis_d2', 'robis_d3', 'robis_d4')
LEVELS = ('Low', 'Unclear', 'High')
REASONS = tuple(f'R{i}' for i in range(1, 11))
RULES = ('seven', 'explicit', 'robis', 'joint', 'joint_explicit')


def load():
    data = SOURCE.read_bytes()
    if hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest() != BLOB:
        raise ValueError('Input differs from preregistered Git blob')
    with SOURCE.open(newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 48 or len({r['bib_key'] for r in rows}) != 48:
        raise ValueError('Expected 48 distinct reviews')
    return rows


def documented(r, explicit):
    for item in ITEMS:
        value = r[item]
        if value == 'Yes':
            continue
        if item in ('i11_stat_methods', 'i15_pub_bias') and value == 'No_MA':
            continue
        if not explicit and (value == 'Partial_Yes' or
                             (item == 'i7_excluded_list' and value == 'Yes_In_Supp')):
            continue
        return False
    return True


def audit(rows):
    by_key = {}
    matches = 0
    for r in rows:
        key = r['bib_key']
        reasons = r['reasons'].split(';')
        if key in by_key or not set(reasons) <= set(REASONS):
            raise ValueError(key)
        entry = by_key[key] = dict(reasons=reasons)
        if r['access_level'] != 'FULL_TEXT_VERIFIED':
            if any(r[i] != 'UA' for i in ITEMS + DOMAINS + ('robis_phase3',)):
                raise ValueError('Scored inaccessible record ' + key)
            entry['status'] = 'pending'
            continue
        worst = max((r[d] for d in DOMAINS), key=LEVELS.index)
        entry['matches_worst'] = worst == r['robis_phase3']
        matches += entry['matches_worst']
        if r['review_type'] == 'Umbrella_Overview':
            entry['status'] = 'overview'
            continue
        low = worst == r['robis_phase3'] == 'Low'
        seven, explicit = documented(r, False), documented(r, True)
        entry.update(status='primary', seven=seven, explicit=explicit,
                     robis=low, joint=low and seven, joint_explicit=low and explicit)

    def collect(reason=None):
        subset = {k: v for k, v in by_key.items() if reason is None or reason in v['reasons']}
        missing = [k for k, v in subset.items() if v['status'] == 'pending']
        primary = [k for k, v in subset.items() if v['status'] == 'primary']
        group = dict(n=len(subset), primary=len(primary), pending=missing)
        for rule in RULES:
            keys = [k for k in primary if subset[k][rule]]
            group[rule] = dict(keys=keys, lower=len(keys), upper=len(keys)+len(missing))
        return group

    groups = {r: collect(r) for r in REASONS}
    bounds = {}
    for rule in RULES:
        bounds[rule] = {label: [r for r, g in groups.items() if g[rule][limit] >= n]
                        for label, limit, n in [('observed', 'lower', 1),
                                                 ('possible', 'upper', 1),
                                                 ('redundant', 'lower', 2)]}
    return dict(blob=BLOB, matched_worst=matches, overall=collect(), coverage=bounds,
                by_reason=groups, reviews=by_key)


if __name__ == '__main__':
    result = audit(load())
    (HERE / 'coverage.json').write_text(json.dumps(result, indent=2) + '\n')
    for k in ('overall', 'coverage', 'matched_worst'):
        print(k, result[k])
    for reason, group in result['by_reason'].items():
        print(reason, group['n'], group['primary'], len(group['pending']),
              *(group[rule]['lower'] for rule in RULES), group['joint']['upper'])
