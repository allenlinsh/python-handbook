import json
from pathlib import Path
import tempfile
import unittest

from exercises.ex24_run_report import render_report


class RunReportTests(unittest.TestCase):
    def compare(self, roster, rows):
        records = [{"case": case, "arm": arm, "won": won} for case, arm, won in rows]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "résultats.json"
            path.write_text(json.dumps(records, ensure_ascii=False), encoding="utf-8")
            return render_report(iter(roster), path)

    def test_pairs_by_case_and_keeps_both_missing_lists(self):
        roster = ["e", "c", "a", "f", "d", "b", "g"]
        rows = [
            ("d", "after", True), ("c", "before", True), ("a", "after", True),
            ("b", "after", False), ("a", "before", False), ("b", "before", True),
            ("c", "after", True), ("f", "before", False), ("g", "before", False),
            ("g", "after", False),
        ]
        expected = ('{"assigned":7,"gained":1,"lost":1,"missing_after":["e","f"],'
                    '"missing_before":["d","e"],"paired":4}\n')
        self.assertEqual(self.compare(roster, rows), expected)
        self.assertEqual(self.compare(reversed(roster), reversed(rows)), expected)

    def test_empty_roster_and_no_results(self):
        empty = json.loads(self.compare([], []))
        self.assertEqual(empty, {"assigned": 0, "paired": 0, "gained": 0, "lost": 0,
                                 "missing_before": [], "missing_after": []})
        missing = json.loads(self.compare(["雪", "a"], []))
        self.assertEqual(missing["missing_after"], ["a", "雪"])
        self.assertEqual(missing["missing_before"], ["a", "雪"])
        self.assertEqual(missing["paired"], 0)

    def test_a_missing_baseline_is_not_a_gain(self):
        report = json.loads(self.compare(["a", "b"], [("a", "after", True), ("b", "before", True)]))
        self.assertEqual([report["paired"], report["gained"], report["lost"]], [0, 0, 0])

    def test_rejects_bad_assignments_or_outcomes(self):
        for roster, rows in (
            (["a", "a"], []),
            (["a"], [("a", "after", True), ("a", "after", False)]),
            (["a"], [("x", "before", False)]),
            (["a"], [("a", "other", True)]),
            (["a"], [("a", "after", 1)]),
        ):
            with self.subTest(roster=roster, rows=rows), self.assertRaises(ValueError):
                self.compare(roster, rows)
