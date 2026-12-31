"""Offline checks for a fixed denominator, reconciliation and sensitivity rules."""
from pathlib import Path
import csv
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import appraise as audit
import human_packet


class TestAppraisal(unittest.TestCase):
    def test_missing_key_is_not_a_loss(self):
        test = audit.group({'a', 'b'}, {'a', 'b'}, {'a'}, {'joint': set()})
        self.assertFalse(test['lost'])
        self.assertEqual(test['missing'], ['b'])
        self.assertTrue(audit.group({'a', 'b'}, {'a'}, {'a', 'b'}, {'joint': {'b'}})['lost'])

    def test_reconciliation(self):
        for f in audit.FIELDS:
            for a in audit.alphabet(f):
                for b in audit.alphabet(f):
                    expected = a if a == b else 'U'
                    if f == 'I4' and {a, b} == {'P', 'Y'}:
                        expected = 'P'
                    self.assertEqual(audit.reconcile(f, a, b), expected)

    def test_required_fields(self):
        good = {f: audit.alphabet(f)[0] for f in audit.FIELDS}
        self.assertEqual(audit.failures(good), [])
        for f in audit.FIELDS:
            row = dict(good, **{f: 'U'})
            self.assertEqual(audit.failures(row), [] if f in audit.QUESTIONS else [f])
            self.assertEqual(audit.failures(row, phase=True), [f])
        partial = dict(good, I4='P', I11='X', I15='X')
        self.assertEqual(audit.failures(partial), [])
        self.assertEqual(audit.failures(partial, strict=True), ['I4'])

    def test_bad_codes_and_locators(self):
        example = {f: audit.alphabet(f)[0] + ' Search 42' for f in audit.FIELDS}
        for cell in ['X Wrong item 1', 'Y', 'Y No locator', 'Y Outside 112']:
            with self.assertRaises(ValueError):
                audit.parse(dict(example, I4=cell), 'test', 100)

    def test_blank_worksheet(self):
        with (audit.HERE / 'blank_appraisal.csv').open() as stream:
            header, *rows = csv.reader(stream)
        self.assertEqual(header, human_packet.IDENTITY + human_packet.FIELDS)
        self.assertEqual(rows, human_packet.worksheet())
        self.assertEqual(human_packet.QUESTIONS, audit.FIELDS)
        self.assertTrue(all(not any(row[2:]) for row in rows))

    def test_raw_to_paper(self):
        summary, rows, conflicts = audit.audit()
        self.assertEqual(len(rows), 48)
        self.assertEqual(len(summary['overall']['paired']), 37)
        self.assertEqual(len(summary['overviews']), 2)
        self.assertEqual(len(summary['overall']['missing']), 9)
        self.assertEqual(len(summary['overall']['original']), 6)
        self.assertEqual(len(summary['coverage']['original']), 5)
        self.assertEqual(summary['comparisons'], 37 * 15)
        self.assertEqual(summary['matches'] + sum(c[1] == 'primary' for c in conflicts), 37 * 15)
        for k, kind, _, status, a, b, merged, *_ in rows:
            if status == 'unresolved' or kind == 'overview':
                self.assertNotIn(k, summary['overall']['paired'])
                continue
            self.assertEqual(len(merged), 15)
            self.assertEqual(sum(x != y for x, y in zip(a, b)), sum(c[0] == k for c in conflicts))
            if k in summary['overall']['joint']:
                self.assertIn(k, summary['overall']['reader_A'])
                self.assertIn(k, summary['overall']['reader_B'])
        for path, contents in audit.outputs().items():
            self.assertEqual(path.read_text(), contents, path.name)


if __name__ == '__main__':
    unittest.main()
