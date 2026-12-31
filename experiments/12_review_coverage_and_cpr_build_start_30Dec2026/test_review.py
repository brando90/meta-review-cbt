import csv
import importlib.util
import json
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('review_coverage', HERE / 'audit_coverage.py')
review = importlib.util.module_from_spec(spec)
spec.loader.exec_module(review)


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.rows = review.load()
        self.result = review.audit(self.rows)

    def test_frozen_output(self):
        self.assertEqual(self.result, json.loads((HERE / 'coverage.json').read_text()))
        self.assertEqual(self.result['matched_worst'], 35)
        self.assertEqual(self.result['overall']['primary'], 33)
        self.assertEqual(self.result['overall']['joint']['lower'], 6)
        self.assertEqual(self.result['overall']['joint_explicit']['lower'], 3)

    def test_single_review_in_two_reasons(self):
        result = review.audit([self.rows[0]])
        self.assertEqual(result['overall']['joint']['lower'], 1)
        self.assertEqual(result['coverage']['joint']['observed'], ['R1', 'R2'])
        self.assertFalse(result['coverage']['joint_explicit']['observed'])
        self.assertFalse(result['coverage']['joint']['redundant'])

    def test_coverage_ceiling_and_robustness(self):
        joint = self.result['coverage']['joint']
        self.assertEqual(joint['observed'], ['R1', 'R2', 'R4', 'R7', 'R8'])
        self.assertEqual(joint['redundant'], ['R1', 'R2'])
        self.assertEqual(set(review.REASONS) - set(joint['possible']), {'R3'})
        self.assertEqual(self.result['by_reason']['R3']['robis']['lower'], 3)
        self.assertEqual(self.result['coverage']['joint_explicit']['observed'], ['R4','R7','R8'])

    def test_low_summary_does_not_override_domain(self):
        row = dict(self.rows[0], robis_d3='High')
        result = review.audit([row])
        self.assertEqual(result['matched_worst'], 0)
        self.assertEqual(result['overall']['joint']['lower'], 0)
        self.assertEqual(result['overall']['seven']['lower'], 1)

    def test_pending_and_overview(self):
        missing = next(r for r in self.rows if r['access_level'] != 'FULL_TEXT_VERIFIED')
        umbrella = next(r for r in self.rows if r['review_type'] == 'Umbrella_Overview')
        self.assertEqual(review.audit([missing, umbrella])['overall']['joint'],
                         dict(keys=[], lower=0, upper=1))
        with self.assertRaises(ValueError):
            review.audit([dict(missing, i2_protocol='Yes')])
        with self.assertRaises(ValueError):
            review.audit([missing, missing])

    def test_retrieval_ledger(self):
        with (HERE / 'retrieval.csv').open() as f:
            records = list(csv.DictReader(f))
        pending = {r['bib_key']: r['doi'] for r in self.rows if r['access_level'] != 'FULL_TEXT_VERIFIED'}
        self.assertEqual(len(records), 13)
        self.assertEqual({r['bib_key']: r['doi'] for r in records}, pending)
        for status, count in [('pdf', 4), ('viewer', 4), ('unresolved', 5)]:
            self.assertEqual(sum(r['status'] == status for r in records), count)
        for r in records:
            self.assertTrue(r['url'].startswith('https://') and r['locator'])
            if r['status'] == 'pdf':
                self.assertRegex(r['sha256'], '^[0-9a-f]{64}$')
            else:
                self.assertFalse(r['sha256'])
