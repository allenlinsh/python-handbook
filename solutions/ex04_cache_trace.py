"""Worked solution for 04 · Replay a cache trace."""

from collections import OrderedDict


def replay_cache(capacity, operations):
    if capacity <= 0:
        raise ValueError("capacity must be positive")

    entries = OrderedDict()
    reads = []
    evictions = []
    for operation in operations:
        action, key = operation[:2]
        if action == "get":
            reads.append(entries.get(key))
            if key in entries:
                entries.move_to_end(key)
        else:
            entries[key] = operation[2]
            entries.move_to_end(key)
            if len(entries) > capacity:
                victim, _ = entries.popitem(last=False)
                evictions.append(victim)
    return reads, evictions
