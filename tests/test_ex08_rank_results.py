import unittest

from exercises.ex08_rank_results import rank_results


class RankResultsTests(unittest.TestCase):
    def test_score_before_elapsed_time(self):
        rows = [("a", 0, 1), ("b", 4, 15), ("c", -1, 0), ("d", 4, 3)]
        self.assertEqual(rank_results(iter(rows)), [rows[3], rows[1], rows[0], rows[2]],
                         "Higher score wins. Break score ties by shorter elapsed time.")

    def test_exact_ties_preserve_arrival_order(self):
        rows = [("z", 2, 4), ("c", 5, 9), ("a", 2, 4), ("q", 2, 4)]
        self.assertEqual(rank_results(rows), [rows[1], rows[0], rows[2], rows[3]],
                         "Run IDs do not determine the order of ties.")

    def test_input_order_is_unchanged(self):
        rows = [("s", 0, 1), ("t", 1, 1)]
        expected = rows.copy()
        ranked = rank_results(rows)
        self.assertEqual(rows, expected)
        self.assertIsNot(ranked, rows)

    def test_empty_and_duplicate_records(self):
        self.assertEqual(rank_results(iter([])), [])
        row = ("r", 1, 7)
        self.assertEqual(rank_results([row, row]), [row, row],
                         "Ranking must preserve repeated records.")
