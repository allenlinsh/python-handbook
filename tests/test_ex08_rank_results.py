from exercises.ex08_rank_results import rank_results


def test_score_before_elapsed_time():
    rows = [("a", 0, 1), ("b", 4, 15), ("c", -1, 0), ("d", 4, 3)]
    expected = [rows[3], rows[1], rows[0], rows[2]]
    assert rank_results(iter(rows)) == expected, (
        "Higher score wins. Break score ties by shorter elapsed time."
    )


def test_exact_ties_preserve_arrival_order():
    rows = [("z", 2, 4), ("c", 5, 9), ("a", 2, 4), ("q", 2, 4)]
    expected = [rows[1], rows[0], rows[2], rows[3]]
    assert rank_results(rows) == expected, "Run IDs do not determine the order of ties."


def test_input_order_is_unchanged():
    rows = [("s", 0, 1), ("t", 1, 1)]
    expected = rows.copy()
    ranked = rank_results(rows)
    assert rows == expected
    assert ranked is not rows


def test_empty_and_duplicate_records():
    assert rank_results(iter([])) == []
    row = ("r", 1, 7)
    assert rank_results([row, row]) == [row, row], "Ranking must preserve repeated records."
