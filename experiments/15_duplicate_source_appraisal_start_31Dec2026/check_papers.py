"""Check both anonymous PDFs, the repeated table and the eight-page brief."""
import re
import subprocess

from appraise import HERE, audit, check
from render import TABLE, latex, markdown

PAPER = HERE.parents[1] / 'latex'


def inspect():
    summary = audit()[0]
    check(TABLE.read_text() == latex(summary), 'Stale manuscript table')
    check((HERE / 'results.md').read_text().endswith(markdown(summary) + '\n'), 'Stale result tables')
    for name in ['brief', 'main', 'cpr']:
        pdf = PAPER / (name + '.pdf')
        info = subprocess.check_output(['pdfinfo', pdf], text=True)
        pdftext = subprocess.check_output(['pdftotext', '-layout', pdf, '-'], text=True)
        pages = [x for x in pdftext.split('\f') if x.strip()]
        log = (PAPER / (name + '.log')).read_text(errors='replace')
        check(not re.search(r'Overfull |undefined|^! |multiply defined|Float too large',
                            log, re.M | re.I), 'Compile ' + name)
        check('??' not in pdftext and '[CITE:' not in pdftext, 'References ' + name)
        check(re.search(r'493\s+of\s+555', pdftext), 'Missing findings ' + name)
        if name in ('cpr', 'brief'):
            urls = subprocess.check_output(['pdfinfo', '-url', pdf], text=True)
            check(not re.search(r'brando|miranda|stanford\.edu|meta-review-cbt|@|'
                                r'^Author:[ \t]*\S.*$', info + pdftext + urls, re.I | re.M),
                  'Identifying metadata, text or link ' + name)
        if name == 'brief':
            check(len(pages) == 8 and re.search(r'(?m)^Pages:\s+8$', info), 'Eight pages')
            check(all(len(page.strip()) > 900 for page in pages), 'Sparse page')
            check('References' in pages[6] and 'References' in pages[7], 'Reference placement')
            check('Clinical implications' in pdftext, 'Clinical implications')
            check(len(re.findall(r'\\bibcite\{', (PAPER / 'brief.aux').read_text())) == 39,
                  'Reference count')
        print(name, len(pages), 'pages')


if __name__ == '__main__':
    inspect()
