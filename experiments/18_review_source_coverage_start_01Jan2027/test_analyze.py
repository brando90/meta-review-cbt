import json
import unittest
from collections import Counter

import analyze as coverage


def synthetic_register():
    by_reason = {
        "R1": {"paired": ["shared", "backup"], "joint": ["shared", "backup"], "missing": []},
        "R2": {"paired": ["shared"], "joint": ["shared"], "missing": ["later"]},
        "R3": {"paired": [], "joint": [], "missing": ["later"]},
    }
    for row in by_reason.values():
        for field in coverage.CREDIT:
            row.setdefault(field, [])
    overall = {field: sorted({key for row in by_reason.values() for key in row[field]})
               for field in by_reason["R1"]}
    return {"registered": 4, "usable": 3, "overviews": ["overview"],
            "overall": overall, "by_reason": by_reason}


class SyntheticTests(unittest.TestCase):
    def test_repeated_sources_and_excluded_overview(self):
        register = synthetic_register()
        status, edges, _ = coverage.build_graph(register, tuple(register["by_reason"]))
        self.assertEqual(len(status), 4)
        self.assertEqual(status["overview"], "excluded_overview")
        self.assertEqual(Counter(edge["source"] for edge in edges),
                         {"shared": 2, "backup": 1, "later": 2})
        self.assertTrue(all(not edge["credit"] for edge in edges if edge["source"] == "later"))

    def test_source_removal_with_shared_topics_and_backup(self):
        observed = {"shared": {"R1", "R2", "R3"}, "backup": {"R1"}}
        status = ["shared", "backup", "later", "overview"]
        losses = coverage.removal_losses(status, observed, ("R1", "R2", "R3"))
        self.assertEqual(losses["shared"], {"lost_reasons": ["R2", "R3"], "drop": 2, "remaining": 1})
        self.assertTrue(all(losses[key]["drop"] == 0 for key in status[1:]))

    def test_shared_unresolved_source_can_skip_exact_level(self):
        count, frontier = coverage.minimum_frontier({"R1"}, {"one": {"R2", "R3"}}, ("R1", "R2", "R3", "R4"))
        self.assertEqual(count, 2)
        self.assertIsNone(frontier[2]["exactly"])
        self.assertEqual(frontier[2]["at_least"]["min_sources"], 1)
        self.assertEqual(frontier[3]["exactly"]["required_sources"], ["one"])
        self.assertIsNone(frontier[4]["at_least"])

    def test_alternate_sources_and_required_sources(self):
        candidates = {"z": {"R1"}, "b": {"R2"}, "a": {"R2"}, "noop": {"R3"}}
        count, frontier = coverage.minimum_frontier({"R3"}, candidates, ("R1", "R2", "R3"))
        self.assertEqual(count, 16)
        self.assertEqual(frontier[3]["exactly"], {
            "min_sources": 2, "witness": ["a", "z"], "witness_reasons": ["R1", "R2", "R3"],
            "number_of_minimum_subsets": 2, "required_sources": ["z"],
        })

    def test_no_candidate_sources(self):
        count, frontier = coverage.minimum_frontier({"R1"}, {}, ("R1", "R2"))
        self.assertEqual(count, 1)
        self.assertIsNone(frontier[0]["exactly"])
        self.assertEqual(frontier[0]["at_least"]["min_sources"], 0)
        self.assertEqual(frontier[1]["exactly"]["min_sources"], 0)
        self.assertIsNone(frontier[2]["exactly"])

    def test_rejects_overview_credit(self):
        register = synthetic_register()
        register["by_reason"]["R1"]["paired"].append("overview")
        register["by_reason"]["R1"]["joint"].append("overview")
        with self.assertRaisesRegex(ValueError, "Invalid primary source assignments"):
            coverage.build_graph(register, tuple(register["by_reason"]))

    def test_rejects_overlapping_status_groups(self):
        register = synthetic_register()
        register["overviews"].append("later")
        with self.assertRaisesRegex(ValueError, "must be disjoint"):
            coverage.build_graph(register, tuple(register["by_reason"]))

    def test_rejects_credit_for_unresolved_source(self):
        register = synthetic_register()
        register["by_reason"]["R2"]["joint"].append("later")
        with self.assertRaisesRegex(ValueError, "outside paired primary"):
            coverage.build_graph(register, tuple(register["by_reason"]))

    def test_rejects_duplicates_within_explanation(self):
        register = synthetic_register()
        register["by_reason"]["R1"]["paired"].append("shared")
        with self.assertRaisesRegex(ValueError, "Duplicate key"):
            coverage.build_graph(register, tuple(register["by_reason"]))

    def test_rejects_disagreement_with_overall_list(self):
        register = synthetic_register()
        register["overall"]["joint"].remove("backup")
        with self.assertRaisesRegex(ValueError, "disagree with the overall list"):
            coverage.build_graph(register, tuple(register["by_reason"]))


class DatedReceiptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = coverage.analyze(json.loads(coverage.receipt("summary.json")), coverage.receipt("results.md"))

    def test_published_table_and_coverage(self):
        check = self.result["reproduction"]
        self.assertEqual(check["table_count_mismatches"], [])
        self.assertEqual(check["aggregate_coverage_mismatches"], [])
        self.assertTrue(check["observed_matches"])
        self.assertTrue(check["ceiling_matches"])
        counts = self.result["counts_by_explanation"]

        def covered(rule):
            return {reason for reason, row in counts.items() if row[rule]}

        self.assertEqual(covered("reader_A"), {"R1", "R4", "R8"})
        self.assertEqual(covered("reader_B"), {"R1", "R4", "R7", "R8"})
        self.assertEqual(covered("either"), covered("reader_A") | covered("reader_B"))
        self.assertEqual(covered("joint"), {"R1", "R4", "R8"})
        self.assertEqual(covered("strict"), {"R4", "R8"})
        self.assertEqual(self.result["observed"]["reasons"], ["R1", "R4", "R8"])
        self.assertEqual(self.result["unresolved_scenario"]["ceiling_reasons"],
                         ["R1", "R2", "R4", "R5", "R6", "R8", "R10"])

    def test_graph_and_global_removals(self):
        graph = self.result["graph"]
        self.assertEqual(Counter(graph["source_status"].values()),
                         {"paired_primary": 37, "unresolved_primary": 9, "excluded_overview": 2})
        self.assertEqual(len(graph["edges"]), 53)
        self.assertEqual(len({(edge["source"], edge["reason"]) for edge in graph["edges"]}), 53)
        expected = {
            "observed": {"Ijaz2018TRD": "R4", "ostinelli2025adultnma": "R1", "vanginneken2021primary": "R8"},
            "all_unresolved_eligible": {"Vittengl2007Relapse": "R5", "carlucci2021up": "R10",
                                        "cuijpers2017components": "R2", "vanginneken2021primary": "R8"},
        }
        for scenario, losses in self.result["single_source_removal"].items():
            total = 3 if scenario == "observed" else 7
            self.assertEqual(losses.keys(), graph["source_status"].keys())
            for key, row in losses.items():
                lost_reasons = [expected[scenario][key]] if key in expected[scenario] else []
                self.assertEqual(row, {"lost_reasons": lost_reasons, "drop": len(lost_reasons),
                                       "remaining": total - len(lost_reasons)})

    def test_frontier_via_independent_mask_enumeration(self):
        scenario = self.result["unresolved_scenario"]
        graph = self.result["graph"]
        candidates = scenario["candidate_sources"]
        feasible = {}
        for mask in range(1 << len(candidates)):
            selected = [key for index, key in enumerate(candidates) if mask & (1 << index)]
            topics = {edge["reason"] for edge in graph["edges"]
                      if "joint" in edge["credit"] or edge["source"] in selected}
            feasible.setdefault(len(topics), []).append(selected)
        self.assertEqual(scenario["subsets_examined"], 512)
        self.assertEqual(set(feasible), {3, 4, 5, 6, 7})
        for row in scenario["frontier"]:
            target = row["target"]
            for mode, options in (
                ("exactly", feasible.get(target, [])),
                ("at_least", [o for total, rows in feasible.items() if total >= target for o in rows]),
            ):
                actual = row[mode]
                if not options:
                    self.assertIsNone(actual)
                    continue
                first = min(options, key=lambda sources: (len(sources), sources))
                minimum = [sources for sources in options if len(sources) == len(first)]
                self.assertEqual(actual["min_sources"], len(first))
                self.assertEqual(actual["witness"], first)
                self.assertEqual(actual["number_of_minimum_subsets"], len(minimum))
                self.assertEqual(set(actual["required_sources"]),
                                 {key for key in first if all(key in sources for sources in minimum)})


if __name__ == "__main__":
    unittest.main()
