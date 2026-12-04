"""04 · Replay a cache trace

A cache holds a fixed number of keys. When full, a new key replaces the one
used least recently. Predict the reads and the evicted key for this example:

    capacity 2: put A=1, put B=2, get A, put C=3

reads [1]
cache history
[A]
[A B]
[B A]
[A C]
evictions [B]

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
    if capacity <= 0:
        raise ValueError("capacity must be positive")

    cache = {}
    reads = []
    evictions = []
    for op in operations:
        action = op[0]  # "put" or "get"
        key = op[1]
        if action == "get":
            if key in cache:
                # hit
                read_val = cache[key]
                reads.append(read_val)
                cache.pop(key)
                cache[key] = read_val
            else:
                # miss
                reads.append(None)
        if action == "put":
            val = op[2]
            if len(cache) == capacity:
                oldest_cached_item = next(iter(cache))
                cache.pop(oldest_cached_item)
                if oldest_cached_item[0] != key:
                    evictions.append(oldest_cached_item[0])
            cache[key] = val
    return reads, evictions


from collections import OrderedDict


def replay_cache_alt(capacity, operations):
    """Return (reads, evictions), two lists in chronological order. Start empty.

    The input contains ("put", key, value) and ("get", key) tuples. Keys are
    strings and values are integers. A successful get, insertion or overwrite
    makes its key the most recently used. A missed get records None and leaves
    the cache alone. An overwrite takes no extra slot. Raise ValueError for a
    nonpositive capacity. You may assume all operations have valid shapes.
    """
    if capacity <= 0:
        raise ValueError("capacity must be positive")

    cache = OrderedDict()
    reads = []
    evictions = []
    for op in operations:
        action = op[0]  # "put" or "get"
        key = op[1]
        if action == "get":
            reads.append(cache.get(key))
            if key in cache:
                cache.move_to_end(key)
        if action == "put":
            cache[key] = op[2]
            cache.move_to_end(key)
            if len(cache) > capacity:
                evicted_key, _ = cache.popitem(last=False)
                evictions.append(evicted_key)
    return reads, evictions
