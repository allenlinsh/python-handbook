import unittest

from exercises.ex18_queue_paths import shortest_path


class QueuePathTests(unittest.TestCase):
    def test_zero_edges_and_missing_nodes(self):
        self.assertEqual(shortest_path({}, "n42", "n42"), ["n42"])
        self.assertIsNone(shortest_path({}, "n42", "n99"))

    def test_shorter_branch_wins_over_first_branch(self):
        graph = {"s": ["a", "b"], "a": ["c"], "c": ["d"], "b": ["d"]}
        self.assertEqual(shortest_path(graph, "s", "d"), ["s", "b", "d"])

    def test_neighbor_order_breaks_a_tie(self):
        graph = {"s": ["z", "a"], "a": ["t"], "z": ["t"]}
        self.assertEqual(shortest_path(graph, "s", "t"), ["s", "z", "t"])

    def test_cycles_duplicates_and_unreachable_goal(self):
        class Neighbors(list):
            def __init__(self, nodes):
                super().__init__(nodes)
                self.expansions = 0

            def __iter__(self):
                self.expansions += 1
                if self.expansions > 5:
                    raise AssertionError("Check whether a node has already been visited.")
                return super().__iter__()

        graph = {"a": Neighbors(["a", "b", "b"]), "b": ["a", "sink"], "other": ["a"]}
        self.assertIsNone(shortest_path(graph, "a", "other"))
        self.assertEqual(shortest_path(graph, "a", "sink"), ["a", "b", "sink"])

    def test_long_directed_chain(self):
        graph = {str(i): [str(i + 1)] for i in range(1200)}
        self.assertEqual(shortest_path(graph, "0", "1200"), [str(i) for i in range(1201)])
