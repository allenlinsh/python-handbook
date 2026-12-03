"""19 · Locate an insertion point

Given a sorted sequence of integers, return the first index whose value is
at least target. Return len(values) when all values are smaller. The input
supports len() and indexing. Leave it unchanged.

    lower_bound([2, 5, 5, 9], 5) == 1

Predict the result for 6 and for an empty input. Implement the binary search
yourself with O(log n) indexed reads and O(1) extra space. Afterward compare
your boundary choices with the standard library.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-19

Reading: https://docs.python.org/3/library/bisect.html#bisect.bisect_left
"""


def lower_bound(values, target):
    raise NotImplementedError("Find the leftmost insertion index.")
