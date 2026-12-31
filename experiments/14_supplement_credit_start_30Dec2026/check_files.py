"""Check supplementary file identities and example locators for the credited reviews."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET
import zipfile

HERE = Path(__file__).resolve().parent


def check_appendix(data):
    text = subprocess.check_output(
        ['pdftotext', '-f', '139', '-l', '788', '-', '-'], input=data
    ).decode()
    pages = text.split('\f')
    if ('S6. EXCLUDED STUDIES' not in pages[0] or 'Aarskog 1977' not in pages[0]
            or 'Markowitz 2017' not in pages[306]
            or any('Reason for exclusion' not in pages[i] for i in (0, 306, 649))):
        raise ValueError('Check appendix pagination and exclusions')


def check_supplement(data):
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        doc = ET.fromstring(archive.read('word/document.xml'))
    for table in doc.findall('.//w:tbl', ns):
        rows = [[''.join(t.text or '' for t in cell.findall('.//w:t', ns)).strip()
                 for cell in row.findall('w:tc', ns)] for row in table.findall('w:tr', ns)]
        if rows and rows[0] == ['Study ID', 'Reason for exclusion (PICO)', 'Details']:
            examples = {r[0]: r[1] for r in rows[1:] if len(r) == 3 and r[2]}
            if examples.get('Borden 1986') == 'Study type' and examples.get('Fava 1997') == 'Population':
                return
    raise ValueError('Check Supplement 4, eTable 4')


def check(download=False):
    audit = json.loads(next(HERE.parent.glob('12_*/coverage.json')).read_text())
    keys = audit['overall']['joint']['keys']
    with next(HERE.parent.glob('09_*/data/expanded*.csv')).open() as f:
        cohort = {r['bib_key']: r['doi'] for r in csv.DictReader(f)
                  if r['bib_key'] in keys and r['i7_excluded_list'] == 'Yes_In_Supp'}
    with (HERE / 'receipts.tsv').open() as f:
        records = list(csv.DictReader(f, delimiter='\t'))
    checks = {'ostinelli2025adultnma': check_appendix, 'pompoli2018dismantling': check_supplement}
    if set(checks) != set(cohort) or len(records) != len(cohort) or cohort != {
            r['key']: r['doi'] for r in records}:
        raise ValueError('Supplement cohort changed')
    for record in records:
        if not re.fullmatch('[0-9a-f]{64}', record['sha256']) or not record['locator']:
            raise ValueError('Missing receipt')
        if download:
            data = subprocess.check_output([
                'curl', '-fsSL', '--proto', '=https', '--max-time', '45', record['source']
            ])
            if hashlib.sha256(data).hexdigest() != record['sha256']:
                raise ValueError('Changed file ' + record['key'])
            checks[record['key']](data)
    return 'Verified both file hashes and examples' if download else 'Verified cohort and receipt format'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--download', action='store_true', help='Recheck file contents in memory')
    print(check(parser.parse_args().download))
