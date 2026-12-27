#!/usr/bin/env python3
"""Deterministic verification tests for Experiment 06 quantitative audit."""
from __future__ import annotations

import csv
import re
import unittest
from pathlib import Path

EXP_DIR = Path(__file__).resolve().parents[1]
REPO = EXP_DIR.parents[1]
CSV_PATH = EXP_DIR / "data/verified_benchmarks.csv"
BIB_PATH = REPO / "deep-research/references.bib"


def parse_bib() -> dict[str, dict[str, str]]:
    text = BIB_PATH.read_text()
    entries = {}
    for m in re.finditer(r"^@\w+\{([^,]+),\n(.*?)^\}\s*$", text, re.M | re.S):
        key, body = m.groups()
        entries[key] = dict(re.findall(r"^\s+(\w+)\s*=\s*\{(.*)\},?\s*$", body, re.M))
    return entries


class BenchmarkAuditTests(unittest.TestCase):
    def test_all_csv_keys_and_dois_match_references_bib(self) -> None:
        bib = parse_bib()
        with CSV_PATH.open(newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertGreaterEqual(len(rows), 20)
        for r in rows:
            key = r["bib_key"]
            self.assertIn(key, bib, f"Missing BibTeX key: {key}")
            self.assertEqual(
                r["doi"].lower().strip(),
                bib[key].get("doi", "").lower().strip(),
                f"DOI mismatch for {key}",
            )

    def test_numeric_values_and_ci_bounds(self) -> None:
        with CSV_PATH.open(newline="") as f:
            rows = list(csv.DictReader(f))
        for r in rows:
            val = float(r["value"])
            if r["metric"] == "pct":
                self.assertGreaterEqual(val, 0.0)
                self.assertLessEqual(val, 100.0)
            else:
                self.assertGreater(val, 0.0)
                self.assertLess(val, 2.0)
            if r["ci_low"] or r["ci_high"]:
                lo = float(r["ci_low"])
                hi = float(r["ci_high"])
                self.assertLessEqual(lo, val)
                self.assertLessEqual(val, hi)

    def test_generated_pdfs_exist_and_nonempty(self) -> None:
        for name in ("fig1_attenuation_and_components.pdf", "fig2_failure_cascade.pdf"):
            p = REPO / "latex/figures" / name
            self.assertTrue(p.is_file(), f"Missing generated PDF: {p}")
            self.assertGreater(p.stat().st_size, 5000, f"PDF suspiciously small: {p}")


if __name__ == "__main__":
    unittest.main()
