"""Worked solution for 21 · Count recurring events."""

from collections import Counter


def top_counts(labels, limit=3):
    if limit < 0:
        raise ValueError("limit must be nonnegative")
    return Counter(labels).most_common(limit)
