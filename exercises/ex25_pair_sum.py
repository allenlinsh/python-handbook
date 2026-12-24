"""25 · Find a pair in sorted values

Given a sequence of integers sorted in ascending order, return a pair of
indices (i, j) with i < j and values[i] + values[j] == target. Any matching
pair is valid. Return None if there is none. Leave the sequence unchanged.

    pair_sum([1, 3, 6, 8], 9)  # (0, 3) or (1, 2)

Predict the results for [4] and [4, 4] with target 8. Use two indices
moving inward. Aim for O(n) time and O(1) extra space.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-25

Reading: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
"""


def pair_sum(values, target):
    raise NotImplementedError("Find two distinct positions with the requested sum.")
