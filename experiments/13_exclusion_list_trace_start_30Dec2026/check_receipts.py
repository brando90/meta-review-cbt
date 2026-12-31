"""Verify the cohort and file identities, without making appraisal decisions."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import urllib.request

HERE = Path(__file__).resolve().parent


def check(download=False):
    audit = json.loads(next(HERE.parent.glob('12_*/coverage.json')).read_text())
    keys = set(audit['by_reason']['R3']['robis']['keys'])
    with next(HERE.parent.glob('09_*/data/expanded*.csv')).open() as f:
        source = {r['bib_key']: r for r in csv.DictReader(f) if r['bib_key'] in keys}
    with (HERE / 'receipts.tsv').open() as f:
        records = list(csv.DictReader(f, delimiter='\t'))
    if set(source) != {r['key'] for r in records} or len(keys) != 3:
        raise ValueError('Candidate set changed')
    for r in records:
        original = source[r['key']]
        if original['doi'] != r['doi'] or original['i7_excluded_list'] != 'No_Counts_Only':
            raise ValueError(r['key'])
        if r['sha256'] == 'unresolved':
            if r['key'] != 'carpenter2018cbt':
                raise ValueError(r['source'])
            continue
        if not re.fullmatch('[0-9a-f]{64}', r['sha256']):
            raise ValueError('Invalid digest')
        if download:
            with urllib.request.urlopen(r['source'], timeout=25) as response:
                if hashlib.sha256(response.read()).hexdigest() != r['sha256']:
                    raise ValueError('Content changed or unavailable at ' + r['source'])
    return 'Verified membership and ' + ('downloaded file hashes' if download else 'receipt format')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--download', action='store_true', help='Recheck the available public files in memory')
    print(check(parser.parse_args().download))
