import unittest

from exercises.ex21_counters import top_counts


class CounterTests(unittest.TestCase):
    def test_ranks_counts_then_first_appearance(self):
        labels = iter(["z", "a", "r", "a", "z", "r", "r", "m"])
        self.assertEqual(top_counts(labels), [("r", 3), ("z", 2), ("a", 2)])

    def test_case_sensitive_and_shorter_than_limit(self):
        self.assertEqual(top_counts(["OK", "ok", "OK"], 6), [("OK", 2), ("ok", 1)])

    def test_empty_and_zero(self):
        self.assertEqual(top_counts([]), [])
        self.assertEqual(top_counts(["a"], 0), [])

    def test_rejects_negative_limit(self):
        with self.assertRaises(ValueError):
            top_counts(["x"], -1)
