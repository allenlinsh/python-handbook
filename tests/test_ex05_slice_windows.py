import pytest

from exercises.ex05_slice_windows import context_window


def test_center_and_zero_radius():
    assert context_window("abcdef", 3, 1) == "cde"
    assert context_window((8, 5, 2), 1, 0) == (5,), "A zero-radius window contains the marked item."


def test_windows_clip_at_both_edges():
    assert context_window("abcd", 0, 2) == "abc", "A window that starts before the first item starts at zero."
    assert context_window("abcd", 3, 1) == "cd"
    assert context_window((1, 2), 0, 10) == (1, 2)


def test_list_result_can_be_edited_independently():
    items = ["a", "b", "c"]
    window = context_window(items, 1, 3)
    assert isinstance(window, list)
    window.pop()
    assert items == ["a", "b", "c"], "The input list was modified."


@pytest.mark.parametrize(("items", "index"), [([], 0), ([1, 2], -1), ([1, 2], 2)])
def test_index_must_name_an_existing_item(items, index):
    with pytest.raises(IndexError):
        context_window(items, index, 0)


def test_negative_radius():
    with pytest.raises(ValueError):
        context_window("abc", 0, -1)
