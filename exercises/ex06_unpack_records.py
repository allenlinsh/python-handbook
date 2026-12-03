"""06 · Unpack a record

A measurement contains a run ID, a score and zero or more tags. Unpack one
record into (run_id, score, tags), where tags is a list. Leave values as given
and preserve tag order and duplicates. Input can be a one-pass iterator.
Raise ValueError if either required field is missing.

    unpack_record(("r5", 0, "cpu")) == ("r5", 0, ["cpu"])

Predict what the tags list contains if the input has exactly two fields.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-06

Reading: https://docs.python.org/3/reference/simple_stmts.html#assignment-statements
"""


def unpack_record(fields):
    raise NotImplementedError("Unpack the required fields and collect the tags.")
