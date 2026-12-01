import pytest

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


def test_empty_sequence():
    assert lower_bound([], 4) == 0


@pytest.mark.parametrize(("target", "expected"), [(2, 0), (4, 0), (6, 1)])
def test_singleton(target, expected):
    assert lower_bound([4], target) == expected


@pytest.mark.parametrize(
    ("target", "expected"), [(-6, 0), (-2, 1), (0, 3), (1, 3), (8, 6), (20, 7)]
)
def test_duplicates_and_gaps(target, expected):
    values = (-5, -2, -2, 1, 1, 1, 9)
    assert lower_bound(values, target) == expected


def test_input_remains_unchanged():
    values = [1, 1, 8]
    assert lower_bound(values, 2) == 2
    assert values == [1, 1, 8]


def test_logarithmic_reads():
    values = IndexedValues(1_000_000)
    assert lower_bound(values, 1_799_999) == 900_000
