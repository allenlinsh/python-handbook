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

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-16

https://docs.python.org/3/tutorial/classes.html#generators
"""


def merge_events(left, right):
    raise NotImplementedError("Merge the streams without collecting them into lists.")
