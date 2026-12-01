import pytest

from exercises.ex21_counters import top_counts


def test_ranks_counts_then_first_appearance():
    labels = iter(["z", "a", "r", "a", "z", "r", "r", "m"])
    assert top_counts(labels) == [("r", 3), ("z", 2), ("a", 2)]


def test_case_sensitive_and_shorter_than_limit():
    assert top_counts(["OK", "ok", "OK"], 6) == [("OK", 2), ("ok", 1)]


def test_empty_and_zero():
    assert top_counts([]) == []
    assert top_counts(["a"], 0) == []


def test_rejects_negative_limit():
    with pytest.raises(ValueError):
        top_counts(["x"], -1)
