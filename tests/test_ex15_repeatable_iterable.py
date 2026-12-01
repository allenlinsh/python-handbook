import pytest

from exercises.ex15_repeatable_iterable import EventSequence


def test_independent_iterators_can_be_interleaved():
    events = EventSequence(["a", "b", "c"])
    first, second = iter(events), iter(events)
    assert next(first) == "a"
    assert next(first) == "b"
    assert next(second) == "a", "The second traversal must start at the beginning."
    assert list(first) == ["c"]
    assert list(second) == ["b", "c"]


def test_one_pass_input_supports_multiple_complete_traversals():
    events = EventSequence(iter(["a", "a", "b"]))
    assert list(events) == ["a", "a", "b"]
    assert list(events) == ["a", "a", "b"]


def test_snapshot_survives_changes_to_source():
    source = ["before"]
    events = EventSequence(source)
    source[:] = ["after"]
    assert list(events) == ["before"]


def test_exhausted_and_empty_iterators():
    iterator = iter(EventSequence(["only"]))
    assert next(iterator) == "only"
    with pytest.raises(StopIteration):
        next(iterator)
    with pytest.raises(StopIteration):
        next(iterator)
    assert list(EventSequence([])) == []
