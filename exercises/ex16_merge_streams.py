"""16 · Merge two event streams

Implement merge_events(left, right). Each input yields (timestamp, label)
pairs, already sorted by integer timestamp. Return an iterator that yields
every pair in timestamp order. For equal timestamps, emit left events first
and preserve the original order within each stream. Labels are strings.

The streams may be unbounded. Calling merge_events must consume no records.
While iterating, hold at most one unreturned record from each input.

    left = [(2, "z"), (4, "y")]
    right = [(2, "a"), (3, "b")]
    # Predict the four labels before implementing the merge.

(2, "z") (2, "a") (3, "b") (4, "y") -> "z" "a" "b" "y"

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-16

https://docs.python.org/3/tutorial/classes.html#generators
"""


def merge_events(left, right):
    left_stream = iter(left)
    right_stream = iter(right)
    left_event = next(left_stream, None)
    right_event = next(right_stream, None)

    while left_event is not None and right_event is not None:
        if left_event[0] <= right_event[0]:
            yield left_event
            left_event = next(left_stream, None)
        else:
            yield right_event
            right_event = next(right_stream, None)

    if left_event is not None:
        yield left_event
        yield from left_stream
    if right_event is not None:
        yield right_event
        yield from right_stream


def merge_events_failed(left, right):
    event_stream = []
    left_stream = iter(left)
    right_stream = iter(right)

    current_left = next(left_stream, None)
    current_right = next(right_stream, None)

    while current_left is not None and current_right is not None:
        if current_left[0] <= current_right[0]:
            event_stream.append(current_left)
            current_left = next(left_stream, None)
        elif current_left[0] > current_right[0]:
            event_stream.append(current_right)
            current_right = next(right_stream, None)
    # stream the rest
    if current_left is None:
        while current_right is not None:
            event_stream.append(current_right)
            current_right = next(right_stream, None)
    else:
        while current_left is not None:
            event_stream.append(current_left)
            current_left = next(left_stream, None)
    print(event_stream)
    return iter(event_stream)
