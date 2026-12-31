"""Synthetic 48-source fixtures and a check of the actual unscored template."""

import contextlib
import csv
import io
import tempfile
import unittest
from pathlib import Path

import validate_appraisals as validator


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.a = self.root / "a.csv"
        self.b = self.root / "b.csv"
        self.blank = self.root / "blank_appraisal.csv"
        self.reconciliation = self.root / "reconciliation.csv"
        receipts = []
        blank_rows = []
        self.forms = []
        for i in range(48):
            key, doi = f"S{i:02}", f"10.9999/synthetic{i:02}"
            available = i < 39
            receipt = dict.fromkeys(validator.SOURCE_HEADER, "")
            receipt.update(key=key, doi=doi, lines="100" if available else "0",
                           identity="DOI" if available else "unresolved")
            if available:
                receipt.update(filename=f"{key}.pdf", sha256="a" * 64, text_sha256="b" * 64)
            receipts.append(receipt)
            row = dict.fromkeys(validator.FORM_HEADER, "")
            row.update(key=key, doi=doi)
            blank_rows.append(row.copy())
            if available:
                row.update(access_disposition="full_text", source_version="v1")
                for field, allowed in validator.CODES.items():
                    row[field] = allowed[0]
                    row[field + validator.EVIDENCE_SUFFIX] = "Synthetic rationale | p. 2"
            else:
                row.update(access_disposition="unavailable",
                           remaining_uncertainty="No complete file in synthetic receipt")
            self.forms.append(row)
        self.write(self.root / "sources.tsv", validator.SOURCE_HEADER, receipts, "\t")
        self.write(self.blank, validator.FORM_HEADER, blank_rows)
        self.form(self.a, self.forms)
        self.form(self.b, reversed(self.forms))

    def write(self, path, header, rows, delimiter=","):
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, header, delimiter=delimiter)
            writer.writeheader()
            writer.writerows(rows)

    def form(self, path, rows):
        self.write(path, validator.FORM_HEADER, rows)

    def run_cli(self, argv, reference=None):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = validator.main(argv, reference or self.root)
        return code, output.getvalue()

    def check(self, reviewer_a="synthetic-a", reviewer_b="synthetic-b", attest=True,
              reconcile=False):
        args = ["validate", str(self.a), str(self.b),
                "--reviewer-a", reviewer_a, "--reviewer-b", reviewer_b]
        if attest:
            args.append("--attest-independent")
        if reconcile:
            args.extend(["--reconciliation", str(self.reconciliation)])
        return self.run_cli(args)

    def assert_blocked(self, expected, **kwargs):
        code, output = self.check(**kwargs)
        self.assertEqual(code, 1, output)
        self.assertIn(expected, output)
        self.assertIn("BLOCKED", output)
        self.assertNotIn("PASS", output)

    def introduce_conflict(self):
        self.forms[0]["A"] = "N"
        self.form(self.b, self.forms)

    def reconcile(self, **changes):
        row = dict(key="S00", field="A", a_code="Y", b_code="N", status="resolved",
                   decision="U", rationale="Both synthetic locators checked",
                   claim_impact="Synthetic implication documented")
        row.update(changes)
        self.write(self.reconciliation, validator.RECONCILIATION_HEADER, [row])

    def test_complete_pair_accepts_reordered_rows_and_unavailable_sources(self):
        before = (self.a.read_bytes(), self.b.read_bytes())
        code, output = self.check()
        self.assertEqual(code, 0, output)
        self.assertIn("Paired usable full texts: 39/39", output)
        self.assertIn("9 unresolved", output)
        self.assertIn("Human interpretation remains", output)
        self.assertEqual(before, (self.a.read_bytes(), self.b.read_bytes()))

    def test_duplicate_key_and_doi_with_same_row_count(self):
        self.forms[-1] = self.forms[0].copy()
        self.form(self.b, self.forms)
        self.assert_blocked("duplicate source key")
        self.assert_blocked("duplicate DOI")
        self.assert_blocked("S47: missing source row")

    def test_doi_duplicates_are_case_insensitive(self):
        self.forms[1]["doi"] = self.forms[0]["doi"].upper()
        self.form(self.b, self.forms)
        self.assert_blocked("duplicate DOI")

    def test_doi_for_wrong_key_is_rejected(self):
        self.forms[0]["doi"], self.forms[1]["doi"] = self.forms[1]["doi"], self.forms[0]["doi"]
        self.form(self.b, self.forms)
        self.assert_blocked("DOI differs from source receipts")

    def test_missing_disposition_is_rejected(self):
        self.forms[-1]["access_disposition"] = ""
        self.form(self.b, self.forms)
        self.assert_blocked("specify full_text or unavailable")

    def test_unavailable_needs_access_note_and_no_codes(self):
        self.forms[-1]["remaining_uncertainty"] = ""
        self.forms[-1]["A"] = "Y"
        self.form(self.b, self.forms)
        self.assert_blocked("unavailable full text must be unscored")
        self.assert_blocked("unavailable full text needs an access note")

    def test_receipt_backed_source_cannot_be_skipped_by_both(self):
        row = self.forms[0]
        row.update(dict.fromkeys(validator.APPRAISAL_FIELDS, ""))
        row.update(access_disposition="unavailable", remaining_uncertainty="Synthetic gap")
        self.form(self.a, self.forms)
        self.form(self.b, reversed(self.forms))
        self.assert_blocked("receipt-backed full text needs an appraisal")

    def test_unresolved_receipt_cannot_be_upgraded_in_a_form(self):
        self.forms[-1].update(access_disposition="full_text", source_version="candidate")
        self.form(self.b, self.forms)
        self.assert_blocked("full text unresolved in dated receipts")

    def test_missing_evidence_location_or_rationale(self):
        self.forms[0].update(A_evidence_and_location="Rationale only",
                             B_evidence_and_location=" | p. 4",
                             C_evidence_and_location="Rationale |   ")
        self.form(self.b, self.forms)
        for field in ("A", "B", "C"):
            self.assert_blocked(f"{field} needs a rationale and evidence location")

    def test_codes_follow_item_specific_rubric(self):
        self.forms[0].update(I4="P", I11="X", I15="X", I7="P", overall="Y", C="")
        self.form(self.b, self.forms)
        code, output = self.check()
        self.assertEqual(code, 1, output)
        for field in ("I7", "overall", "C"):
            self.assertIn(f"missing or invalid code for {field}", output)
        for field in ("I4", "I11", "I15"):
            self.assertNotIn(f"missing or invalid code for {field}", output)

    def test_source_versions_must_match(self):
        self.forms[0]["source_version"] = "v2"
        self.form(self.b, self.forms)
        self.assert_blocked("source versions differ")

    def test_source_version_is_required(self):
        self.forms[0]["source_version"] = ""
        self.form(self.b, self.forms)
        self.assert_blocked("missing source version")

    def test_same_normalized_reviewer_identity_is_rejected(self):
        self.assert_blocked("reviewer IDs must be distinct", reviewer_b=" SYNTHETIC-A ")

    def test_empty_reviewer_identity_is_rejected(self):
        self.assert_blocked("provide both pseudonymous reviewer IDs", reviewer_b=" ")

    def test_independence_attestation_is_required(self):
        self.assert_blocked("model-blind completion must be attested", attest=False)

    def test_same_file_under_another_name_is_rejected(self):
        self.b = self.root / "alias.csv"
        self.b.symlink_to(self.a)
        self.assert_blocked("two separate worksheet files are required")

    def test_unrecorded_disagreement_blocks_validation(self):
        self.introduce_conflict()
        self.assert_blocked("S00 A: unresolved disagreement")

    def test_documented_unresolved_disagreement_still_blocks(self):
        self.introduce_conflict()
        self.reconcile(status="unresolved", decision="")
        self.assert_blocked("S00 A: unresolved disagreement", reconcile=True)

    def test_documented_resolution_can_pass_without_rewriting_forms(self):
        self.introduce_conflict()
        self.reconcile()
        paths = (self.a, self.b, self.reconciliation)
        before = [path.read_bytes() for path in paths]
        code, output = self.check(reconcile=True)
        self.assertEqual(code, 0, output)
        self.assertIn("1 total, 1 documented as resolved", output)
        self.assertEqual(before, [path.read_bytes() for path in paths])

    def test_stale_resolution_cannot_close_disagreement(self):
        self.introduce_conflict()
        self.reconcile(b_code="U")
        self.assert_blocked("worksheet codes differ from this record", reconcile=True)
        self.assert_blocked("S00 A: unresolved disagreement", reconcile=True)

    def test_resolution_without_claim_impact_cannot_close_disagreement(self):
        self.introduce_conflict()
        self.reconcile(claim_impact="")
        self.assert_blocked("rationale and claim impact are required", reconcile=True)

    def test_extraneous_reconciliation_is_rejected(self):
        self.reconcile()
        self.assert_blocked("no matching disagreement", reconcile=True)

    def test_blank_rejects_any_populated_appraisal_cell_without_echoing_it(self):
        rows = [{**dict.fromkeys(validator.FORM_HEADER, ""), "key": row["key"], "doi": row["doi"]}
                for row in self.forms]
        rows[0].update(A="synthetic-score", remaining_uncertainty=" ")
        self.form(self.blank, rows)
        code, output = self.run_cli(["check-blank"])
        self.assertEqual(code, 1, output)
        self.assertIn("nonempty A", output)
        self.assertIn("nonempty remaining_uncertainty", output)
        self.assertNotIn("synthetic-score", output)

    def test_blank_rejects_unexpected_score_column(self):
        header = (*validator.FORM_HEADER, "score")
        self.write(self.blank, header, [])
        code, output = self.run_cli(["check-blank"])
        self.assertEqual(code, 1, output)
        self.assertIn("unexpected header", output)

    def test_actual_blank_worksheet_has_only_keys_and_dois(self):
        code, output = self.run_cli(["check-blank"], validator.EXPERIMENT_15)
        self.assertEqual(code, 0, output)
        self.assertIn("48 sources", output)
        self.assertIn("contains only registered keys and DOIs", output)


if __name__ == "__main__":
    unittest.main()
