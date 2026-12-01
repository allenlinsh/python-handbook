import unittest

from exercises.ex19_lower_bound import lower_bound


class IndexedValues:
    """Expose an evenly spaced sequence without allocating its elements."""

    def __init__(self, size):
        self.size = size
        self.reads = 0

    def __len__(self):
        return self.size

    def __getitem__(self, index):
        if not isinstance(index, int):
            raise AssertionError("Use individual indices instead of slicing.")
        if not 0 <= index < self.size:
            raise IndexError(index)
        self.reads += 1
        if self.reads > 4 * self.size.bit_length():
            raise AssertionError("Too many reads. Reduce the search interval each step.")
        return index * 2


class LowerBoundTests(unittest.TestCase):
    def test_empty_and_singleton(self):
        self.assertEqual(lower_bound([], 4), 0)
        for target, expected in [(2, 0), (4, 0), (6, 1)]:
            with self.subTest(target=target):
                self.assertEqual(lower_bound([4], target), expected)

    def test_duplicates_and_gaps(self):
        values = (-5, -2, -2, 1, 1, 1, 9)
        for target, expected in [(-6, 0), (-2, 1), (0, 3), (1, 3), (8, 6), (20, 7)]:
            with self.subTest(target=target):
                self.assertEqual(lower_bound(values, target), expected)

    def test_input_remains_unchanged(self):
        values = [1, 1, 8]
        self.assertEqual(lower_bound(values, 2), 2)
        self.assertEqual(values, [1, 1, 8])

    def test_logarithmic_reads(self):
        values = IndexedValues(1_000_000)
        self.assertEqual(lower_bound(values, 1_799_999), 900_000)
