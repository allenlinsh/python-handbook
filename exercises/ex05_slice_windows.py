"""05 · Slice a window

A trace marks one decision. Return the part of the sequence from radius items
before that decision through radius items after it. Clip at either end.
For example, decision 0 with radius 1 in "abcd" gives "ab".
Predict what decision 2 with radius 1 gives before running the tests.

"bcd"

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-05

Support strings, tuples and lists. Preserve their type. For a list, return a
new list. The index and radius are integers. Raise IndexError for an index
outside 0 through len(items) - 1, including on empty input. Raise ValueError
for a negative radius. Tests give at most one invalid argument at a time.

Reading: https://docs.python.org/3/tutorial/introduction.html#text
"""


def context_window(items, index, radius):
    if not 0 <= index < len(items):
        raise IndexError("index outside the range")
    if radius < 0:
        raise ValueError("radius cannot be negative")
    return items[max(0, index - radius) : index + radius + 1]


from collections import deque


def context_window_alt(items, index, radius):
    if len(items) == 0 or index < 0 or index >= len(items):
        raise IndexError("index outside the range")
    if radius < 0:
        raise ValueError("radius cannot be negative")

    seq = deque()
    seq.append(items[index])
    for i in range(1, radius + 1):
        if index + i <= len(items) - i:
            seq.append(items[index + i])
        if index - i >= 0:
            seq.appendleft(items[index - i])
    if isinstance(items, list):
        return list(seq)
    if isinstance(items, tuple):
        return tuple(seq)
    if isinstance(items, str):
        return "".join(s for s in seq)
