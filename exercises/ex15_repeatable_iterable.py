"""15 · Traverse the same events twice

Implement EventSequence(events). At construction, take a snapshot of the
strings from a finite iterable, including a generator that can only be read
once. Preserve order and duplicates. Each call to iter(sequence) returns a
fresh iterator that advances independently and raises StopIteration at the end.

    events = EventSequence(["a", "b"])
    first, second = iter(events), iter(events)
    # Predict next(first), next(first), next(second).

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-15

https://docs.python.org/3/tutorial/classes.html#iterators
"""


class EventSequence:
    def __init__(self, events):
        raise NotImplementedError("Capture the events for this sequence.")

    def __iter__(self):
        raise NotImplementedError("Return an iterator for this traversal.")
