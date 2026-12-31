"""Rebuild numbered full-text packets offline from the named source files.

No article text is distributed. Set --fetch to retry the experiment 12 links.
"""
import argparse
import csv
import hashlib
import re
import subprocess
import textwrap
import unicodedata
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
BUILD = HERE.parents[1] / '_build'
PACK = BUILD / 'w4sources'
CACHE = BUILD / 'w4files'
REGISTER = next(HERE.parent.glob('09_*/data/expanded*.csv'))
LEDGER = next(HERE.parent.glob('12_*/retrieval.csv'))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def get_file(r):
    dest = CACHE / (r['bib_key']+'.pdf')
    if dest.exists():
        return 'cached'
    response = subprocess.run(['curl', '--proto', '=https', '-sSL', '-w', '%{http_code}',
                               '--max-time', '35', r['url']], stdout=subprocess.PIPE)
    data, code = response.stdout[:-3], response.stdout[-3:].decode()
    if response.returncode:
        return f'curl error {response.returncode}'
    if code != '200' or not data.startswith(b'%PDF'):
        return f'HTTP {code} no usable PDF'
    if r['sha256'] and digest(data) != r['sha256']:
        return 'hash mismatch'
    dest.write_bytes(data)
    return 'downloaded'


def extract(path):
    if path.suffix == '.pdf':
        body = subprocess.check_output(['pdftotext', str(path), '-']).decode()
        blocks = re.split(r'\n\s*\n|\f', body)
    elif path.suffix == '.xml':
        def walk(node):
            if node.tag in ('article-title', 'title', 'p', 'tr', 'caption', 'label', 'list-item'):
                yield ''.join(node.itertext())
            else:
                for child in node:
                    yield from walk(child)
        blocks = walk(ET.parse(path).getroot())
    else:
        soup = BeautifulSoup(path.read_bytes(), 'html.parser')
        body = soup.find('article') or soup
        tags = ['h1', 'h2', 'h3', 'h4', 'h5', 'title', 'article-title',
                'p', 'tr', 'list-item', 'li', 'caption', 'label']
        blocks = [el.get_text(' ', strip=True) for el in body.find_all(tags)
                  if not el.find_parent(tags)]
    lines = []
    for block in blocks:
        normalized = unicodedata.normalize('NFKC', ' '.join(block.split()))
        lines.extend(textwrap.wrap(normalized, width=180, break_long_words=False))
    return ''.join(f'{i} {s}\n' for i, s in enumerate(lines, 1))


def prepare(fetch):
    PACK.mkdir(exist_ok=True, parents=True)
    CACHE.mkdir(exist_ok=True)
    with LEDGER.open() as handle:
        ledger = {r['bib_key']: r for r in csv.DictReader(handle)}
    with REGISTER.open() as handle:
        rows = list(csv.DictReader(handle))
    if fetch:
        with ThreadPoolExecutor(4) as pool:
            attempts = dict(zip(ledger, pool.map(get_file, ledger.values())))
        (CACHE / 'attempts.tsv').write_text(''.join(f'{k}\t{s}\n' for k, s in attempts.items()))
    attempts_path = CACHE / 'attempts.tsv'
    if not attempts_path.exists():
        raise SystemExit('Run with --fetch for retrieval receipts first')
    attempts = dict(line.split('\t') for line in attempts_path.read_text().splitlines())
    bib = (HERE.parents[1] / 'deep-research/references.bib').read_text()
    with next(HERE.parent.glob('14_*/receipts.tsv')).open() as handle:
        (PACK / 'supplements.tsv').write_text(handle.read())
    with (CACHE / 'manifest.tsv').open('w') as out:
        writer = csv.writer(out, delimiter='\t', lineterminator='\n')
        writer.writerow(('key', 'doi', 'source', 'receipt', 'filename', 'sha256',
                         'text_sha256', 'lines', 'identity'))
        for r in sorted(rows, key=lambda x: x['bib_key']):
            k, doi = r['bib_key'], r['doi']
            stem = 'opinvisindi_ostinelli' if k == 'ostinelli2025adultnma' else k
            paths = [p for d in ['exp08_cache', 'exp09_oa_probe', 'w4files']
                     for p in (BUILD / d).glob(stem+'*') if p.suffix in {'.xml', '.pdf', '.html'}]
            source = ledger[k]['url'] if k in ledger else r['pmcid_or_oa']
            base = [k, doi, source, attempts.get(k, 'local')]
            if not paths:
                writer.writerow(base + ['', '', '', 0, 'unresolved'])
                continue
            if len(paths) != 1:
                raise ValueError(paths)
            path, = paths
            raw = path.read_bytes()
            sha = digest(raw)
            if k in ledger and ledger[k]['sha256'] and sha != ledger[k]['sha256']:
                raise ValueError(k)
            text = extract(path)
            found = doi.lower() in (raw[:30000].lower().decode(errors='ignore') + text[:12000].lower())
            if not found:
                entry = bib.split('{' + k + ',', 1)[1].split('\n}', 1)[0]
                title = re.search(r'title\s*=\s*\{(.*)\}', entry)[1]
                def compact(value):
                    return re.sub('[^a-z]', '', value.lower())
                if compact(title) not in compact(text[:1200]) or doi.lower() not in entry.lower():
                    raise ValueError('Check identity of ' + k)
            if not all(re.search(pattern, text, re.I) for pattern in
                       ('method|search', 'result', 'discussion|limitation|conclusion')):
                raise ValueError('Incomplete text for ' + k)
            print(k, len(text), 'DOI' if found else 'title')
            (PACK / (k+'.txt')).write_text(text)
            writer.writerow(base + [path.relative_to(BUILD), sha, digest(text.encode()),
                                    len(text.splitlines()), 'DOI' if found else 'title and bibliography'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch', action='store_true')
    prepare(parser.parse_args().fetch)
