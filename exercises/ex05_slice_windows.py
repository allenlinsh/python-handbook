"""05 · Slice a window

A trace marks one decision. Return the part of the sequence from radius items
before that decision through radius items after it. Clip at either end.
For example, decision 0 with radius 1 in "abcd" gives "ab".
Predict what decision 2 with radius 1 gives before running the tests.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-05

Support strings, tuples and lists. Preserve their type. For a list, return a
new list. The index and radius are integers. Raise IndexError for an index
outside 0 through len(items) - 1, including on empty input. Raise ValueError
for a negative radius. Tests give at most one invalid argument at a time.

Reading: https://docs.python.org/3/tutorial/introduction.html#text
"""


def context_window(items, index, radius):
    raise NotImplementedError("Return the part of the sequence around index.")
