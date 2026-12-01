import pytest

from exercises.ex20_stable_priority_queue import JobQueue


def test_lower_integer_runs_first():
    queue = JobQueue()
    for priority in (3, 0, -2):
        queue.push(priority, str(priority))
    assert [queue.pop() for _ in range(3)] == ["-2", "0", "3"]


def test_fifo_ties_with_unorderable_payloads():
    queue = JobQueue()
    jobs = [{"id": "z"}, {"id": "a"}, object()]
    for job in jobs:
        queue.push(1, job)
    for job in jobs:
        assert queue.pop() is job, "An equal priority preserves insertion order."


def test_arrivals_between_pops():
    queue = JobQueue()
    queue.push(4, "wait")
    queue.push(1, "first")
    queue.push(1, "second")
    assert queue.pop() == "first"
    queue.push(1, "third")
    queue.push(-1, "urgent")
    assert [queue.pop() for _ in range(4)] == ["urgent", "second", "third", "wait"]


def test_instances_are_independent_and_empty_raises():
    first, second = JobQueue(), JobQueue()
    first.push(3, None)
    with pytest.raises(IndexError):
        second.pop()
    assert first.pop() is None
    with pytest.raises(IndexError):
        first.pop()
