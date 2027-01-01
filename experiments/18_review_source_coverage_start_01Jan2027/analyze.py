"""Recompute source coverage from the pinned Experiment 15 aggregates offline."""

import argparse
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess


HERE = Path(__file__).resolve().parent
SOURCE_COMMIT = "b148519ae65885db01c2286039e1a5062f6cf42d"
SOURCE_FOLDER = "experiments/15_duplicate_source_appraisal_start_31Dec2026"
REASONS = tuple(f"R{number}" for number in range(1, 11))
CREDIT = ("original", "reader_A", "reader_B", "joint", "survived", "phase",
          "strict", "both", "either", "new")
REPORT_FIELDS = ("paired", "missing", "original", "reader_A", "reader_B",
                 "joint", "phase", "strict", "both", "new")


def receipt(filename):
    return subprocess.run(
        ["git", "--no-lazy-fetch", "show", f"{SOURCE_COMMIT}:{SOURCE_FOLDER}/{filename}"],
        cwd=HERE, check=True, capture_output=True, encoding="utf-8",
    ).stdout


def keys(values, label):
    if not isinstance(values, list) or any(not isinstance(key, str) or not key for key in values):
        raise ValueError(f"Invalid key list: {label}")
    unique = set(values)
    if len(unique) != len(values):
        raise ValueError(f"Duplicate key: {label}")
    return unique


def build_graph(summary, reasons=REASONS):
    """Read the primary topic assignments and credit flags from per-reason lists."""
    overall = summary["overall"]
    paired = keys(overall["paired"], "overall.paired")
    missing = keys(overall["missing"], "overall.missing")
    overviews = keys(summary["overviews"], "overviews")
    if paired & missing or paired & overviews or missing & overviews:
        raise ValueError("Source groups must be disjoint, including excluded overviews")
    groups = {"paired_primary": paired, "unresolved_primary": missing,
              "excluded_overview": overviews}
    status = {key: group for group, members in groups.items() for key in members}
    if len(status) != summary["registered"] or len(paired | overviews) != summary["usable"]:
        raise ValueError("Source groups disagree with the registered or usable count")
    if set(summary["by_reason"]) != set(reasons):
        raise ValueError("Unexpected explanation keys")

    fields = ("paired", "missing", *CREDIT)
    by_reason = {
        reason: {field: keys(summary["by_reason"][reason][field], f"{reason}.{field}")
                 for field in fields}
        for reason in reasons
    }
    edges = []
    for reason, row in by_reason.items():
        if not row["paired"] <= paired or not row["missing"] <= missing:
            raise ValueError(f"Invalid primary source assignments for {reason}")
        for field in CREDIT:
            if not row[field] <= row["paired"]:
                raise ValueError(f"{reason}.{field} credits a source outside paired primary texts")
        for source in sorted(row["paired"] | row["missing"]):
            edges.append({"reason": reason, "source": source,
                          "credit": [field for field in CREDIT if source in row[field]]})

    for field in fields:
        if set().union(*(row[field] for row in by_reason.values())) != keys(overall[field], field):
            raise ValueError(f"Per-explanation {field} keys disagree with the overall list")
    return status, edges, by_reason


def parse_report(report):
    rows = {}
    for line in report.splitlines():
        if re.match(r"^\| R\d+ \|", line):
            reason, topic, *counts = (cell.strip() for cell in line.strip("|").split("|"))
            if reason in rows or len(counts) != len(REPORT_FIELDS):
                raise ValueError(f"Unexpected dated report row for {reason}")
            rows[reason] = (topic, dict(zip(REPORT_FIELDS, map(int, counts))))
    if set(rows) != set(REASONS):
        raise ValueError("Dated report does not account for all explanations")
    return rows


def covered(by_source, excluded=None):
    return set().union(*(topics for key, topics in by_source.items() if key != excluded))


def removal_losses(status, supporters, order):
    baseline = covered(supporters)
    losses = {}
    for source in sorted(status):
        remaining = covered(supporters, excluded=source)
        lost = sorted(baseline - remaining, key=order.index)
        losses[source] = {"lost_reasons": lost, "drop": len(lost), "remaining": len(remaining)}
    return losses


def minimum_options(options, order):
    if not options:
        return None
    size = min(len(sources) for sources, _ in options)
    optimal = [(sources, topics) for sources, topics in options if len(sources) == size]
    witness, topics = min(optimal, key=lambda option: option[0])
    required = set.intersection(*(set(sources) for sources, _ in optimal))
    return {"min_sources": size, "witness": list(witness),
            "witness_reasons": sorted(topics, key=order.index),
            "number_of_minimum_subsets": len(optimal), "required_sources": sorted(required)}


def minimum_frontier(observed, unresolved, order):
    """Enumerate subsets of distinct unresolved keys, never subsets of edges."""
    options = []
    for size in range(len(unresolved) + 1):
        for sources in combinations(sorted(unresolved), size):
            topics = observed.union(*(unresolved[source] for source in sources))
            options.append((sources, topics))
    return len(options), [
        {"target": target,
         "exactly": minimum_options([(s, t) for s, t in options if len(t) == target], order),
         "at_least": minimum_options([(s, t) for s, t in options if len(t) >= target], order)}
        for target in range(len(order) + 1)
    ]


def analyze(summary, report):
    status, edges, by_reason = build_graph(summary)
    published_rows = parse_report(report)
    observed = {}
    unresolved = {}
    for edge in edges:
        source, reason = edge["source"], edge["reason"]
        if "joint" in edge["credit"]:
            observed.setdefault(source, set()).add(reason)
        if status[source] == "unresolved_primary":
            unresolved.setdefault(source, set()).add(reason)

    all_eligible = observed | unresolved
    baseline_topics = covered(observed)
    ceiling_topics = covered(all_eligible)
    observed_reasons = [reason for reason in REASONS if reason in baseline_topics]
    ceiling_reasons = [reason for reason in REASONS if reason in ceiling_topics]
    subset_count, frontier = minimum_frontier(baseline_topics, unresolved, REASONS)
    counts = {reason: {field: len(sources) for field, sources in row.items()}
              for reason, row in by_reason.items()}
    count_mismatches = [
        {"reason": reason, "field": field, "computed": counts[reason][field], "published": expected}
        for reason, (_, row) in published_rows.items()
        for field, expected in row.items() if counts[reason][field] != expected
    ]
    coverage = {field: [reason for reason in REASONS if by_reason[reason][field]] for field in CREDIT}
    coverage_mismatches = [field for field in CREDIT if coverage[field] != summary["coverage"][field]]
    return {
        "input": {"commit": SOURCE_COMMIT, "folder": SOURCE_FOLDER,
                  "files": ["summary.json", "results.md"], "appraisal": "same-family model extractions"},
        "denominator_explanations": len(REASONS),
        "counts_by_explanation": {reason: {"topic": published_rows[reason][0], **counts[reason]}
                                  for reason in REASONS},
        "graph": {"source_status": dict(sorted(status.items())), "edges": edges},
        "observed": {"reasons": observed_reasons, "sources": sorted(observed)},
        "unresolved_scenario": {"ceiling_reasons": ceiling_reasons,
                                "candidate_sources": sorted(unresolved),
                                "subsets_examined": subset_count, "frontier": frontier},
        "single_source_removal": {"observed": removal_losses(status, observed, REASONS),
                                  "all_unresolved_eligible": removal_losses(status, all_eligible, REASONS)},
        "reproduction": {"table_count_mismatches": count_mismatches,
                         "aggregate_coverage_mismatches": coverage_mismatches,
                         "published_observed_count": 3,
                         "observed_matches": observed_reasons == summary["coverage"]["joint"]
                         and len(observed_reasons) == 3,
                         "published_ceiling_count": 7,
                         "ceiling_matches": ceiling_reasons == summary["ceiling"] and len(ceiling_reasons) == 7},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the committed coverage.json")
    args = parser.parse_args()
    result = analyze(json.loads(receipt("summary.json")), receipt("results.md"))
    output = json.dumps(result, indent=2) + "\n"
    if args.check:
        if (HERE / "coverage.json").read_bytes() != output.encode("utf-8"):
            parser.exit(1, "coverage.json differs from the pinned-input calculation\n")
        check = result["reproduction"]
        if (check["table_count_mismatches"] or check["aggregate_coverage_mismatches"]
                or not check["observed_matches"] or not check["ceiling_matches"]):
            parser.exit(1, "Experiment 15 discrepancy. See the reproduction details in coverage.json\n")
        print("Coverage graph, removals and minima reproduce from the pinned aggregate receipts.")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
