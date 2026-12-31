"""Check the actual review copy, its bibliography and the shared table after building."""
import json
import re
import subprocess
from pathlib import Path

from render_table import OUT, render

HERE = Path(__file__).resolve().parent
PAPER = HERE.parents[1] / 'latex'


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def inspect():
    source = (PAPER / 'cpr.tex').read_text()
    body = (PAPER / 'cpr/review.tex').read_text()
    abstract = source.split(r'\begin{abstract}')[1].split(r'\end{abstract}')[0]
    words = len(re.sub(r'(?m)^%.*$', '', abstract).split())
    keywords = source.split(r'\begin{keyword}')[1].split(r'\end{keyword}')[0].split(r'\sep')
    highlights = (PAPER / 'highlights.txt').read_text().strip().splitlines()
    require(0 < words <= 250 and 1 <= len(keywords) <= 7 and all(k.strip() for k in keywords),
            'abstract or keywords')
    require(3 <= len(highlights) <= 5 and all(0 < len(h) <= 85 for h in highlights), 'highlights')
    require('12pt' in source and r'\doublespacing' in source, 'layout')
    for heading in ('Clinical implications', 'Limitations', 'Conclusion'):
        require(r'\section{' + heading + '}' in body, 'missing ' + heading)
    require('A single coding pass assisted by artificial intelligence' in body
            and 'No second rater independently appraised' in body, 'missing appraisal disclosure')
    require('secondary analyses of open datasets' in source, 'missing secondary analysis disclosure')
    require(OUT.read_text() == render(json.loads((HERE / 'coverage.json').read_text())), 'stale table')
    require(all(f'(R{i})' in body for i in range(1, 11)), 'missing narrative judgment')
    plan = json.loads(next(HERE.parent.glob('11_*/results/pruning_split_metrics.json')).read_text())
    planned = set(plan['retained_primary_anchor_keys'])
    actual = set(re.findall(r'\\bibcite\{([^}]+)\}', (PAPER / 'cpr.aux').read_text()))
    require(len(planned) == 110 and planned <= actual, f'lost references {planned-actual}')
    counts = {}
    for name in ('main', 'cpr'):
        pdf = PAPER / f'{name}.pdf'
        log = (PAPER / f'{name}.log').read_text(errors='replace')
        info = subprocess.check_output(['pdfinfo', pdf], text=True)
        text = subprocess.check_output(['pdftotext', '-layout', pdf, '-'], text=True)
        pages = int(re.search(r'(?m)^Pages:\s*(\d+)', info)[1])
        counts[name] = pages
        require(f'({pages} page' in log, 'log and PDF differ')
        require(not re.search(r'Overfull |undefined (?:references|citations)|'
                              r'multiply defined|Float too large|^! ', log, re.I | re.M), name)
        require('??' not in text and '[CITE:' not in text, 'unresolved reference')
        if name == 'cpr':
            urls = subprocess.check_output(['pdfinfo', '-url', pdf], text=True)
            require(not re.search(r'brando|miranda|stanford\.edu|meta-review-cbt|@|'
                                  r'^Author:[ \t]*\S.*$', info + text + urls, re.I | re.M),
                    'identifying text, metadata or link')
            require(pages <= 50 and 'References' in text, 'inclusive page budget')
            require('Clinical implications' in text and 'Limitations' in text and 'Table 1' in text, 'rendered content')
    return dict(pages=counts, abstract_words=words, keywords=len(keywords),
                highlight_lengths=[len(h) for h in highlights], references=len(actual),
                retained=len(planned & actual), additional=sorted(actual-planned))


if __name__ == '__main__':
    print(json.dumps(inspect(), indent=2))
