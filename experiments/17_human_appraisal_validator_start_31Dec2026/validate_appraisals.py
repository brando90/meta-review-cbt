"""Check worksheet completeness against the dated full-text receipts, offline."""

import argparse
import csv
import re
from dataclasses import dataclass
from pathlib import Path

EXPERIMENT_15 = Path(__file__).resolve().parent.parent / (
    "15_duplicate_source_appraisal_start_31Dec2026"
)
SOURCE_HEADER = (
    "key", "doi", "source", "receipt", "filename", "sha256",
    "text_sha256", "lines", "identity",
)
CODES = {
    "I2": "YNU", "I4": "YPNU", "I7": "YNU", "I9": "YNU",
    "I11": "YNUX", "I13": "YNU", "I15": "YNUX",
    "D1": "LHU", "D2": "LHU", "D3": "LHU", "D4": "LHU",
    "A": "YNU", "B": "YNU", "C": "YNU", "overall": "LHU",
}
EVIDENCE_SUFFIX = "_evidence_and_location"
APPRAISAL_FIELDS = tuple(
    column for item in CODES for column in (item, item + EVIDENCE_SUFFIX)
) + ("clinical_applicability",)
FORM_HEADER = (
    "key", "doi", "source_version", "access_disposition",
    *APPRAISAL_FIELDS, "remaining_uncertainty",
)
RECONCILIATION_HEADER = (
    "key", "field", "a_code", "b_code", "status", "decision", "rationale", "claim_impact",
)


@dataclass(frozen=True)
class Source:
    doi: str
    full_text: bool


def read_rows(path, header, label, delimiter=","):
    """Return rows as dictionaries. Diagnostics name fields without echoing input."""
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.reader(stream, delimiter=delimiter, strict=True)
            if tuple(next(reader, ())) != header:
                raise ValueError(f"{label}: unexpected header")
            rows = []
            for cells in reader:
                if len(cells) != len(header):
                    raise ValueError(f"{label}: wrong column count at line {reader.line_num}")
                rows.append((reader.line_num, dict(zip(header, cells))))
            return rows
    except (OSError, UnicodeError, csv.Error) as exc:
        raise ValueError(f"{label}: unreadable file or malformed table") from exc


def load_sources(path):
    sources = {}
    dois = set()
    for line, row in read_rows(path, SOURCE_HEADER, "source receipts", delimiter="\t"):
        key, doi = row["key"], row["doi"].casefold()
        if not key or not doi or key in sources or doi in dois:
            raise ValueError(f"source receipts: missing or repeated identifier at line {line}")
        full_text = row["identity"] in {"DOI", "title and bibliography"}
        if full_text:
            valid = (
                row["filename"]
                and re.fullmatch(r"[1-9][0-9]*", row["lines"])
                and all(re.fullmatch(r"[0-9a-f]{64}", row[f]) for f in ("sha256", "text_sha256"))
            )
        else:
            valid = (
                row["identity"] == "unresolved"
                and row["lines"] == "0"
                and not any(row[f] for f in ("filename", "sha256", "text_sha256"))
            )
        if not valid:
            raise ValueError(f"source receipts: inconsistent full-text metadata at line {line}")
        sources[key] = Source(doi, full_text)
        dois.add(doi)
    if len(sources) != 48 or sum(source.full_text for source in sources.values()) != 39:
        raise ValueError("source receipts: expected 48 sources, including 39 usable full texts")
    return sources


def index_form(path, sources, label):
    """Require the exact key/DOI pairs, regardless of row order."""
    indexed = {}
    keys = set()
    dois = set()
    issues = []
    for line, row in read_rows(path, FORM_HEADER, label):
        key = row["key"].strip()
        doi = row["doi"].strip().casefold()
        if key in keys:
            issues.append(f"{label}: duplicate source key at line {line}")
        if doi in dois:
            issues.append(f"{label}: duplicate DOI at line {line}")
        keys.add(key)
        dois.add(doi)
        source = sources.get(key)
        if source is None:
            issues.append(f"{label}: unknown source key at line {line}")
        elif source.doi != doi:
            issues.append(f"{label} {key}: DOI differs from source receipts")
        else:
            indexed.setdefault(key, row)
    for key in sources:
        if key not in indexed:
            issues.append(f"{label} {key}: missing source row")
    return indexed, issues


def audit_blank(path, sources):
    indexed, issues = index_form(path, sources, "blank worksheet")
    for key, row in indexed.items():
        for field in FORM_HEADER[2:]:
            if row[field] != "":
                issues.append(f"blank worksheet {key}: nonempty {field}")
    return issues


def read_appraisal(path, sources, label):
    indexed, issues = index_form(path, sources, label)
    scored = {}
    for key, row in indexed.items():
        row = {field: value.strip() for field, value in row.items()}
        prefix = f"{label} {key}"
        access = row["access_disposition"]
        if access == "unavailable":
            if sources[key].full_text:
                issues.append(f"{prefix}: receipt-backed full text needs an appraisal")
            if any(row[field] for field in APPRAISAL_FIELDS):
                issues.append(f"{prefix}: unavailable full text must be unscored")
            if not row["remaining_uncertainty"]:
                issues.append(f"{prefix}: unavailable full text needs an access note")
            continue
        if access != "full_text":
            issues.append(f"{prefix}: specify full_text or unavailable")
            continue
        if not sources[key].full_text:
            issues.append(f"{prefix}: full text unresolved in dated receipts")
            continue

        first_issue = len(issues)
        if not row["source_version"]:
            issues.append(f"{prefix}: missing source version")
        for field, allowed in CODES.items():
            if row[field] not in tuple(allowed):
                issues.append(f"{prefix}: missing or invalid code for {field}")
            rationale, separator, location = row[field + EVIDENCE_SUFFIX].rpartition("|")
            if not separator or not rationale.strip() or not location.strip():
                issues.append(f"{prefix}: {field} needs a rationale and evidence location")
        if len(issues) == first_issue:
            scored[key] = row
    return scored, issues


def check_independence(path_a, path_b, reviewer_a, reviewer_b, attested):
    issues = []
    if not reviewer_a.strip() or not reviewer_b.strip():
        issues.append("provide both pseudonymous reviewer IDs")
    elif reviewer_a.strip().casefold() == reviewer_b.strip().casefold():
        issues.append("reviewer IDs must be distinct")
    if not attested:
        issues.append("independent and model-blind completion must be attested")
    try:
        if path_a.samefile(path_b):
            issues.append("two separate worksheet files are required")
    except OSError:
        issues.append("both worksheet files must be readable")
    return issues


def find_disagreements(scored_a, scored_b, sources):
    issues = []
    conflicts = {}
    paired = 0
    for key in sources:
        if key not in scored_a or key not in scored_b:
            continue
        a, b = scored_a[key], scored_b[key]
        if a["source_version"] != b["source_version"]:
            issues.append(f"{key}: source versions differ")
            continue
        paired += 1
        for field in CODES:
            if a[field] != b[field]:
                conflicts[key, field] = (a[field], b[field])
    return paired, conflicts, issues


def check_reconciliation(path, conflicts):
    issues = []
    seen = set()
    resolved = set()
    if path is not None:
        rows = read_rows(path, RECONCILIATION_HEADER, "reconciliation")
        for line, row in rows:
            row = {field: value.strip() for field, value in row.items()}
            item = (row["key"], row["field"])
            prefix = f"reconciliation line {line}"
            if item in seen:
                issues.append(f"{prefix}: duplicate disagreement record")
                continue
            seen.add(item)
            if item not in conflicts:
                issues.append(f"{prefix}: no matching disagreement")
                continue
            if (row["a_code"], row["b_code"]) != conflicts[item]:
                issues.append(f"{prefix}: worksheet codes differ from this record")
                continue
            if not row["rationale"] or not row["claim_impact"]:
                issues.append(f"{prefix}: rationale and claim impact are required")
                continue
            if row["status"] == "resolved" and row["decision"] in tuple(CODES[item[1]]):
                resolved.add(item)
            elif row["status"] != "unresolved" or row["decision"]:
                issues.append(f"{prefix}: status and decision are inconsistent")
    for key, field in conflicts:
        if (key, field) not in resolved:
            issues.append(f"{key} {field}: unresolved disagreement")
    return len(resolved), issues


def validate_pair(args, sources):
    issues = check_independence(args.form_a, args.form_b, args.reviewer_a,
                                args.reviewer_b, args.attest_independent)
    if issues:
        return issues

    a, issues_a = read_appraisal(args.form_a, sources, "worksheet A")
    b, issues_b = read_appraisal(args.form_b, sources, "worksheet B")
    paired, conflicts, pair_issues = find_disagreements(a, b, sources)
    resolved, reconciliation_issues = check_reconciliation(args.reconciliation, conflicts)
    print(f"Paired usable full texts: {paired}/{sum(s.full_text for s in sources.values())}")
    print(f"Disagreements: {len(conflicts)} total, {resolved} documented as resolved")
    return issues_a + issues_b + pair_issues + reconciliation_issues


def main(argv=None, reference_dir=EXPERIMENT_15):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("check-blank", help="audit the tracked blank worksheet")
    pair = modes.add_parser("validate", help="validate two completed worksheet copies")
    pair.add_argument("form_a", type=Path)
    pair.add_argument("form_b", type=Path)
    pair.add_argument("--reviewer-a", required=True, help="pseudonymous reviewer ID")
    pair.add_argument("--reviewer-b", required=True, help="pseudonymous reviewer ID")
    pair.add_argument("--attest-independent", action="store_true",
                      help="attest distinct, independent, model-blind completion")
    pair.add_argument("--reconciliation", type=Path, help="human reconciliation CSV")
    args = parser.parse_args(argv)

    try:
        sources = load_sources(reference_dir / "sources.tsv")
        available = sum(source.full_text for source in sources.values())
        print(f"Dated source receipts: {len(sources)} sources, {available} usable full texts, "
              f"{len(sources) - available} unresolved")
        issues = audit_blank(reference_dir / "blank_appraisal.csv", sources)
        if not issues and args.mode == "validate":
            issues = validate_pair(args, sources)
    except ValueError as exc:
        issues = [str(exc)]

    for issue in issues:
        print(issue)
    if issues:
        print("BLOCKED")
        return 1
    if args.mode == "check-blank":
        print("PASS: blank worksheet contains only registered keys and DOIs.")
    else:
        print("PASS: worksheet and reconciliation checks passed. Human interpretation remains.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
