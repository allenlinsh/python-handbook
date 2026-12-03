"""08 · Rank tied results

Each result is (run_id, score, elapsed_ms). Return a new list of these records.
Higher scores come first. For equal scores, lower elapsed times come first.
When both numbers tie, preserve arrival order. The input may be any iterable.

    rank_results([("z", 1, 8), ("a", 1, 6)]) == [("a", 1, 6), ("z", 1, 8)]

Predict the order if both elapsed times are 8.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-08

Reading: https://docs.python.org/3/howto/sorting.html#sort-stability-and-complex-sorts
"""


def rank_results(records):
    raise NotImplementedError("Rank by score and elapsed time, preserving exact ties.")
