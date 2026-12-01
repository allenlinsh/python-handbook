import unittest

from exercises.ex16_merge_streams import merge_events


class MergeEventsTests(unittest.TestCase):
    def test_merge_sorted_inputs(self):
        left = iter([(-5, "x"), (3, "y")])
        right = iter([(0, "a"), (1, "b"), (5, "c")])
        self.assertEqual(list(merge_events(left, right)),
                         [(-5, "x"), (0, "a"), (1, "b"), (3, "y"), (5, "c")])

    def test_equal_timestamps_preserve_left_then_right_order(self):
        left = [(2, "z"), (2, "y"), (2, "z")]
        right = [(2, "c"), (2, "a")]
        self.assertEqual(list(merge_events(left, right)), left + right,
                         "Order equal timestamps by source, then by position within the source.")

    def test_empty_stream_on_either_side(self):
        rows = [(0, "a"), (0, "a"), (8, "c")]
        for left, right, expected in [([], [], []), ([], rows, rows), (rows, [], rows)]:
            with self.subTest(left=left, right=right):
                self.assertEqual(list(merge_events(iter(left), iter(right))), expected)

    def test_lazy_consumption_and_bounded_lookahead(self):
        consumed = {"left": 0, "right": 0}
        emitted = {"left": 0, "right": 0}

        def source(side, start):
            for timestamp in range(start, 100, 2):
                consumed[side] += 1
                if consumed[side] > emitted[side] + 2:
                    self.fail(f"Read too far ahead from the {side} stream.")
                yield timestamp, side

        merged = merge_events(source("left", 0), source("right", 1))
        self.assertEqual(consumed, {"left": 0, "right": 0})
        self.assertIs(iter(merged), merged, "Return an iterator.")
        for expected in range(6):
            timestamp, side = next(merged)
            self.assertEqual(timestamp, expected)
            emitted[side] += 1
            for name in consumed:
                self.assertLessEqual(consumed[name] - emitted[name], 1,
                                     f"More than one unreturned record from {name}.")
