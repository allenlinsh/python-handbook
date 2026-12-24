from exercises.ex33_configurations import configurations


def test_zero_choices_and_too_few_names():
    assert configurations([], 0, []) == [()]
    assert configurations(["a", "b"], 0, []) == [()]
    assert configurations(["a"], 2, []) == []


def test_input_order_and_symmetric_conflict():
    names = ["z", "a", "m"]
    conflicts = [("m", "z")]
    assert configurations(names, 2, conflicts) == [("z", "a"), ("a", "m")]
    assert names == ["z", "a", "m"] and conflicts == [("m", "z")]


def test_restore_choices_after_returning():
    assert configurations(["a", "b", "c", "d"], 3, [("b", "d")]) == [
        ("a", "b", "c"), ("a", "c", "d")
    ]


def test_all_pairs_blocked():
    conflicts = [("a", "b"), ("a", "c"), ("b", "c")]
    assert configurations(["a", "b", "c"], 2, conflicts) == []
