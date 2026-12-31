"""Verify the published XML, figure identity and sampled supplementary entries."""
import argparse
import csv
import hashlib
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
URL = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC11683884.1/'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check(download):
    with (HERE / 'receipts.tsv').open() as stream:
        records = list(csv.DictReader(stream, delimiter='\t'))
    require([r['file'] for r in records] ==
            ['PMC11683884.1.xml', 'bmjment-27-1-g003.jpg', 'bmjment-27-1-s001.pdf'], 'File list')
    data = []
    for row in records:
        require(re.fullmatch('[0-9a-f]{64}', row['sha256']) and row['locator'], 'Receipt')
        if download:
            raw = subprocess.check_output(['curl', '-fsSL', '--max-time', '45', '--proto', '=https',
                                           URL + row['file']])
            require(hashlib.sha256(raw).hexdigest() == row['sha256'], row['file'])
            data.append(raw)
    if not download:
        return 'Three receipt formats checked offline'
    xml, figure, pdf = data
    article = ET.fromstring(xml)
    require(article.findtext('.//article-id[@pub-id-type="doi"]') == '10.1136/bmjment-2024-301303',
            'Article identity')
    require('difference=0.42, 95% CI 0.01 to 0.83' in ''.join(article.find('.//abstract').itertext()),
            'Abstract')
    require('iSMD=0.98, 95% CI 0.001 to 0.83' in ''.join(article.find('body').itertext()), 'Body')
    graphic = article.find('.//fig[@id="F3"]//graphic')
    require(graphic.get('{http://www.w3.org/1999/xlink}href') == records[1]['file']
            and figure.startswith(b'\xff\xd8'), 'Figure identity')
    pages = subprocess.check_output(['pdftotext', '-layout', '-', '-'], input=pdf).decode().split('\f')
    for number, start, reason in [(19, '1. Ackermann', 'No CBT components'),
                                  (27, '51. Laezer', 'Did not assess the effects of CBT'),
                                  (35, '106. Young', 'Secondary analysis')]:
        page = ' '.join(pages[number - 1].split())
        entry = page.split(start, 1)[1].split('Reason:', 1)[1].strip()
        require(entry.startswith(reason), f'Exclusion p. {number}')
    require('Appendix 5.' in pages[12] and 'Appendix 6.' in pages[35], 'Appendix bounds')
    require('Appendix 23.' in pages[84], 'Sensitivity analysis')
    sensitivity = ' '.join(pages[84].split()).replace('−', '-')
    problem = sensitivity.split('Problem solving ', 1)[1].split('Relaxation ', 1)[0]
    relaxation = sensitivity.split('Relaxation ', 1)[1].split('Nocebo ', 1)[0]
    for cells, estimate, interval in [(problem, '0.43', '0.30, 0.83'),
                                      (relaxation, '-0.43', '0.03, 0.83')]:
        # Inattention is the fourth outcome in Appendix 23.
        require(cells.split()[3] == estimate and re.findall(r'\(([^)]+)\)', cells)[3] == interval,
                'Check printed inattention row in Appendix 23')
    return ('Three files verified including both texts, three exclusion examples and '
            'two Appendix 23 rows. Read Figure 3 visually.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--download', action='store_true')
    print(check(parser.parse_args().download))
