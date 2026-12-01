"""Worked solution for 08 · Rank tied results."""


def rank_results(records):
    def rank_key(record):
        _, score, elapsed_ms = record
        return -score, elapsed_ms

    return sorted(records, key=rank_key)
