"""04 · Replay a cache trace

A cache holds a fixed number of keys. When full, a new key replaces the one
used least recently. Predict the reads and the evicted key for this example:

    capacity 2: put A=1, put B=2, get A, put C=3

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-04

After passing, reimplement the function in a fresh file from its tests alone.
Use a new trace to explain which operation changed the eviction order.

Reading: https://docs.python.org/3/tutorial/datastructures.html#dictionaries
"""


def replay_cache(capacity, operations):
    """Return (reads, evictions), two lists in chronological order. Start empty.

    The input contains ("put", key, value) and ("get", key) tuples. Keys are
    strings and values are integers. A successful get, insertion or overwrite
    makes its key the most recently used. A missed get records None and leaves
    the cache alone. An overwrite takes no extra slot. Raise ValueError for a
    nonpositive capacity. You may assume all operations have valid shapes.
    """
    raise NotImplementedError("Implement replay_cache")
