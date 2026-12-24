from exercises.ex25_pair_sum import pair_sum


def test_both_ends_move():
    values = [-9, -2, 3, 7, 15]
    assert pair_sum(values, 5) == (1, 3)
    assert values == [-9, -2, 3, 7, 15]


def test_equal_values_require_two_positions():
    assert pair_sum([4], 8) is None
    assert pair_sum([4, 4], 8) == (0, 1)


def test_no_pair():
    assert pair_sum([], 0) is None
    assert pair_sum((-6, -3, 2, 8), 0) is None


def test_any_valid_pair():
    assert pair_sum((1, 3, 6, 8), 9) in [(0, 3), (1, 2)]


def test_long_sequence_of_even_numbers():
    assert pair_sum(range(0, 20_000, 2), 19_999) is None
