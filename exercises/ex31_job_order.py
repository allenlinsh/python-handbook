"""31 · Order jobs by dependency

Each job name maps to a list of distinct jobs that must finish first.
Every prerequisite is also a key. Return a list containing every job
once, after all its prerequisites. Return None if any cycle prevents
completion. Leave the input unchanged.

    jobs = {"fit": ["load"], "load": [], "log": []}
    assert job_order(jobs) == ["load", "log", "fit"]

Use a FIFO queue. Start with ready jobs in dictionary order. When a job
finishes, append newly ready jobs in dictionary order behind those
already waiting. Predict the result if log also requires load.
Aim for O(V + E) time for V jobs and E prerequisite entries.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-31

Reading: https://docs.python.org/3/library/collections.html#collections.deque
"""


def job_order(jobs):
    raise NotImplementedError("Return a valid order or report a cycle.")
