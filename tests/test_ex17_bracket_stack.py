import pytest

from exercises.ex17_bracket_stack import balanced


@pytest.mark.parametrize("text", ["", "abc_123"])
def test_empty_and_unrelated_text(text):
    assert balanced(text) is True


def test_mixed_nested_and_adjacent_pairs():
    assert balanced("call({x: [1, (2)]}) and []") is True


def test_same_counts_can_cross():
    assert balanced("([)]") is False, "Counts alone do not check nesting."


@pytest.mark.parametrize("text", ["(", ")(", "[]}", "{[()]", 'print("]")'])
def test_unmatched_open_and_unmatched_close(text):
    assert balanced(text) is False


def test_deep_nesting():
    assert balanced("(" * 3000 + ")" * 3000) is True
