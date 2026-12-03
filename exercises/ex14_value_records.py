"""14 · Identify runs by value

Use a dataclass to represent a RunKey with two fields, scenario (str) and
seed (int), in that order. Allow positional and keyword construction. Two
keys compare equal exactly when both fields match. Use keys in a dictionary.
Reassigning either field must raise FrozenInstanceError.

Predict whether the lookup succeeds when the two objects are created separately:

    wins = {RunKey("forest", 7): 2}
    wins[RunKey("forest", 7)]

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-14

https://docs.python.org/3/library/dataclasses.html#dataclasses.dataclass
"""


class RunKey:
    pass
