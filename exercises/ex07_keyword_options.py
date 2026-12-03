"""07 · Update named options

Return a new dictionary with the supplied changes. Preserve every other entry.
An omitted option keeps its old value (or stays absent). Explicit None clears
an option by setting its value to None. Zero and empty strings are valid.
Callers must pass label and limit by name. Adjust the function signature.

    update_options({"limit": 5}, limit=None) == {"limit": None}

Predict how the same call behaves when you leave out limit entirely.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-07

Reading: https://docs.python.org/3/tutorial/controlflow.html#special-parameters
"""


def update_options(options, label=None, limit=None):
    raise NotImplementedError("Distinguish omitted options from explicit values.")
