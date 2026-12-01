import unittest

from exercises.ex04_cache_trace import replay_cache


class CacheTraceTests(unittest.TestCase):
    def test_repeated_read_changes_the_next_eviction(self):
        trace = [
            ("put", "a", 1), ("put", "b", 2), ("get", "a"), ("get", "a"),
            ("put", "c", 3), ("get", "b"), ("get", "c"),
        ]
        self.assertEqual(replay_cache(2, iter(trace)), ([1, 1, None, 3], ["b"]))

    def test_overwrite_at_capacity_updates_value_and_recency(self):
        trace = [
            ("put", "a", 1), ("put", "b", 2), ("put", "a", 10),
            ("put", "c", 3), ("get", "a"), ("get", "b"),
        ]
        self.assertEqual(replay_cache(2, trace), ([10, None], ["b"]))

    def test_misses_preserve_order_and_zero_is_a_hit(self):
        trace = [
            ("put", "a", 0), ("put", "b", 1), ("get", "a"),
            ("get", "unknown"), ("put", "c", 2), ("put", "d", 3),
        ]
        self.assertEqual(replay_cache(2, trace), ([0, None], ["b", "a"]))

    def test_capacity_one_and_fresh_start(self):
        self.assertEqual(replay_cache(1, [("put", "a", 2), ("put", "b", 3)]), ([], ["a"]))
        self.assertEqual(replay_cache(1, [("get", "b")]), ([None], []))
        self.assertEqual(replay_cache(2, []), ([], []))

    def test_nonpositive_capacity(self):
        for capacity in (0, -1):
            with self.subTest(capacity=capacity), self.assertRaises(ValueError):
                replay_cache(capacity, [])
