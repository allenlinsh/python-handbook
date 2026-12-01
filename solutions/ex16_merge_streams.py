"""Worked solution for 16 · Merge two event streams."""


def merge_events(left, right):
    left_iter = iter(left)
    right_iter = iter(right)
    left_event = next(left_iter, None)
    right_event = next(right_iter, None)

    while left_event is not None and right_event is not None:
        if left_event[0] <= right_event[0]:
            yield left_event
            left_event = next(left_iter, None)
        else:
            yield right_event
            right_event = next(right_iter, None)

    if left_event is not None:
        yield left_event
        yield from left_iter
    if right_event is not None:
        yield right_event
        yield from right_iter
