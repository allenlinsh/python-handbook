"""21 · Count recurring events

Implement top_counts(labels, limit=3). The input is a one-pass iterable of
case-sensitive strings. Return up to limit (label, count) pairs in descending
count order. Break ties by the order in which each label first appeared.
Return an empty list for a zero limit. Raise ValueError for a negative limit.

Predict which label comes first if "ok" and "retry" both occur twice.
Example: top_counts(["retry", "ok", "ok", "retry"], 1)

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-21

https://docs.python.org/3/library/collections.html#collections.Counter
"""


def top_counts(labels, limit=3):
    raise NotImplementedError("Count labels and rank them.")
