"""33 · Generate compatible configurations

Choose exactly k names from a list of distinct strings. Each pair in
conflicts lists two distinct input names that cannot appear together.
Return a list of tuples in the order produced by combinations(names, k).
Keep the input order within each tuple. Assume 0 <= k and small inputs.

    names = ["cpu", "gpu", "debug"]
    conflicts = [("gpu", "debug")]
    assert configurations(names, 2, conflicts) == [("cpu", "gpu"), ("cpu", "debug")]

Predict the result for k = 0. Use backtracking. Stop extending a choice
as soon as it breaks a rule or too few names remain. Leave inputs unchanged.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-33

Reading: https://docs.python.org/3/library/itertools.html#itertools.combinations
"""


def configurations(names, k, conflicts):
    raise NotImplementedError("List each compatible selection once.")
