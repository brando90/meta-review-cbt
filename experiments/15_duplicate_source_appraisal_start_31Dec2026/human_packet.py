"""Create an unscored worksheet. Never read, infer or export model outcomes."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUESTIONS = 'I2 I4 I7 I9 I11 I13 I15 D1 D2 D3 D4 A B C overall'.split()
IDENTITY = ['key', 'doi']
FIELDS = ['source_version', 'access_disposition']
for question in QUESTIONS:
    FIELDS.extend([question, question + '_evidence_and_location'])
FIELDS.extend(['clinical_applicability', 'remaining_uncertainty'])


def worksheet():
    with (HERE / 'sources.tsv').open() as stream:
        rows = list(csv.DictReader(stream, delimiter='\t'))
    if len(rows) != 48 or len({r['doi'].lower() for r in rows}) != 48:
        raise ValueError('Expected 48 unique articles')
    return [[r[k] for k in IDENTITY] + [''] * len(FIELDS) for r in rows]


if __name__ == '__main__':
    with (HERE / 'blank_appraisal.csv').open('w', newline='') as handle:
        writer = csv.writer(handle, lineterminator='\n')
        writer.writerow(IDENTITY + FIELDS)
        writer.writerows(worksheet())
