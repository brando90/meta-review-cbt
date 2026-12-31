"""Reconcile two fixed extractions without imputing missing reviews."""
import argparse
import collections
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(next(HERE.parent.glob('12_review_*'))))
import audit_coverage as baseline

FIELDS = 'I2 I4 I7 I9 I11 I13 I15 D1 D2 D3 D4 A B C overall'.split()
QUESTIONS = ['A', 'B', 'C']


def check(condition, message):
    if not condition:
        raise ValueError(message)


def alphabet(field):
    if field.startswith('D') or field == 'overall':
        return 'LUH'
    return 'YNU' + {'I4': 'P', 'I11': 'X', 'I15': 'X'}.get(field, '')


def read_tsv(path):
    with path.open(encoding='utf-8', newline='') as stream:
        reader = csv.DictReader(stream, delimiter='\t', quoting=csv.QUOTE_NONE)
        records = {}
        for row in reader:
            k = row.pop('key')
            check(k and k not in records and None not in row and None not in row.values(),
                  f'{path.name} malformed or duplicate {k}')
            records[k] = row
    return records


def parse(row, key, lines):
    check(list(row) == FIELDS, 'Header ' + key)
    codes = {}
    for field, cell in row.items():
        code, _, note = cell.partition(' ')
        check(len(code) == 1 and code in alphabet(field) and len(note) >= 6,
              f'{key} {field}: malformed {cell!r}')
        # Sanity check for a possible line number. Does not verify meaning.
        numbers = re.findall(r'(?<![\w.])\d+(?!\w)', note.replace('L', ' '))
        supp = field == 'I7' and key in ('ostinelli2025adultnma', 'pompoli2018dismantling')
        check(supp or any(1 <= int(n) <= lines for n in numbers),
              f'{key} {field}: inspect locator {note!r}')
        codes[field] = code
    return codes


def reconcile(field, a, b):
    if a == b:
        return a
    if field == 'I4' and {a, b} == {'Y', 'P'}:
        return 'P'
    return 'U'


def failures(row, strict=False, phase=False):
    allowed = dict.fromkeys(FIELDS[:7], 'Y')
    allowed.update(I4='Y' if strict else 'YP', I11='YX', I15='YX')
    allowed.update(dict.fromkeys(FIELDS[7:11] + ['overall'], 'L'))
    if phase:
        allowed.update(dict.fromkeys(QUESTIONS, 'Y'))
    return [field for field, valid in allowed.items() if row[field] not in valid]


def inputs():
    for line in (HERE / 'seal.sha256').read_text().splitlines():
        sha, name = line.split()
        check(hashlib.sha256((HERE / name).read_bytes()).hexdigest() == sha, 'Changed ' + name)
    prior = baseline.audit(baseline.load())
    reviews = prior['reviews']
    sources = read_tsv(HERE / 'sources.tsv')
    check(set(reviews) == set(sources), 'Register mismatch')
    with next(HERE.parent.glob('12_*/retrieval.csv')).open() as stream:
        receipts = {r['bib_key']: r for r in csv.DictReader(stream)}
    for review in baseline.load():
        k = review['bib_key']
        s = sources[k]
        check(s['doi'] == review['doi'], 'DOI mismatch ' + k)
        if int(s['lines']) > 0:
            check(all(re.fullmatch('[0-9a-f]{64}', s[x]) for x in ['sha256', 'text_sha256'])
                  and s['identity'] in ('DOI', 'title and bibliography'), 'Identity ' + k)
            if k in receipts and receipts[k]['sha256']:
                check(receipts[k]['sha256'] == s['sha256'], 'Receipt ' + k)
        else:
            check(not s['sha256'] and s['identity'] == 'unresolved', 'Missing ' + k)
    return prior, sources


def group(keys, original, paired, passed):
    base = keys & original
    survivors = base & passed['joint']
    return dict(original=sorted(base), paired=sorted(keys & paired),
                missing=sorted(keys - paired), survived=sorted(survivors),
                lost=bool(base) and base <= paired and not survivors,
                **{name: sorted(keys & ids) for name, ids in passed.items()})


def audit():
    prior, sources = inputs()
    reviews = prior['reviews']
    raw = [read_tsv(HERE / f'{r}.tsv') for r in 'AB']
    usable = {k for k, r in sources.items() if int(r['lines']) > 0}
    for records in raw:
        check(set(records) == usable, f'Unmatched forms {set(records) ^ usable}')
    overviews = {k for k, r in reviews.items() if r['status'] == 'overview'}
    primary = set(reviews) - overviews
    paired = primary & usable
    original = set(prior['overall']['joint']['keys'])
    rows = []
    conflicts = []
    passed = {name: set() for name in ['reader_A', 'reader_B', 'joint', 'phase', 'strict', 'both']}
    counts = {f: collections.Counter() for f in FIELDS}
    for k in sorted(reviews):
        kind = 'primary' if k in primary else 'overview'
        base = [k, kind, ','.join(reviews[k]['reasons'])]
        if k not in usable:
            rows.append(base + ['unresolved'] + ['NA'] * 6)
            continue
        a, b = [parse(r[k], k, int(sources[k]['lines'])) for r in raw]
        joint = {f: reconcile(f, a[f], b[f]) for f in FIELDS}
        for f in FIELDS:
            if k in paired:
                counts[f][a[f] + b[f]] += 1
            if a[f] != b[f]:
                rule = 'common partial credit' if joint[f] == 'P' else 'pending human review'
                conflicts.append([k, kind, f, a[f], b[f], joint[f], rule])
        rows.append(base + ['paired', *[''.join(r.values()) for r in [a, b, joint]],
                            *[','.join(failures(r)) or 'pass' for r in [a, b, joint]]])
        if k not in paired:
            continue
        for name, row in [('reader_A', a), ('reader_B', b), ('joint', joint)]:
            if not failures(row):
                passed[name].add(k)
        for name, strict, phase in [('phase', False, True), ('strict', True, False),
                                    ('both', True, True)]:
            if not failures(joint, strict, phase):
                passed[name].add(k)
    passed['either'] = passed['reader_A'] | passed['reader_B']
    passed['new'] = set(prior['overall']['pending']) & passed['joint']
    by_reason = {t: group({k for k in primary if t in reviews[k]['reasons']},
                          original, paired, passed) for t in baseline.REASONS}
    groups = group(primary, original, paired, passed)
    agreement = {f: dict(matches=sum(n for pair, n in c.items() if pair[0] == pair[1]),
                         pairs=len(paired), cells=dict(sorted(c.items()))) for f, c in counts.items()}
    summary = dict(registered=len(reviews), usable=len(usable), overviews=sorted(overviews & usable),
                   overall=groups, by_reason=by_reason, agreement=agreement,
                   matches=sum(a['matches'] for a in agreement.values()),
                   comparisons=len(FIELDS) * len(paired),
                   losses=[t for t, g in by_reason.items() if g['lost']],
                   coverage={rule: [t for t, g in by_reason.items() if g[rule]]
                             for rule in ['original', 'survived', *passed]},
                   ceiling=[t for t, g in by_reason.items() if g['joint'] or g['missing']])
    return summary, rows, conflicts


def tsv(rows):
    buf = io.StringIO()
    csv.writer(buf, delimiter='\t', lineterminator='\n').writerows(rows)
    return buf.getvalue()


def outputs():
    report, rows, conflicts = audit()
    return {
        HERE / 'summary.json': json.dumps(report, indent=2) + '\n',
        HERE / 'dispositions.tsv': tsv([['key', 'kind', 'topics', 'status', 'A', 'B',
            'reconciled', 'A_gaps', 'B_gaps', 'reconciled_gaps'], *rows]),
        HERE / 'conflicts.tsv': tsv([['key', 'kind', 'field', 'A', 'B', 'retained',
                                       'disposition'], *conflicts]),
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true', help='Regenerate derived files')
    args = parser.parse_args()
    for path, body in outputs().items():
        if args.write:
            path.write_text(body)
        check(path.read_text() == body, 'Stale ' + path.name)
        print(path.name, hashlib.sha256(body.encode()).hexdigest()[:12])
