"""01 · Function defaults

Predict what the two calls at the bottom will print. Run this file to check.

["start"]
["start", "stop"]

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-01

Fix collect_batch so a call without a buffer starts with a fresh list.
When the caller supplies a list, append the events to that list and return it.

Python tutorial, §4.9.1, Default Argument Values
https://docs.python.org/3/tutorial/controlflow.html#default-argument-values
"""


def collect_batch(events, buffer=None):
    if buffer is None:
        buffer = []
    buffer.extend(events)
    return buffer


if __name__ == "__main__":
    print(collect_batch(["start"]))
    print(collect_batch(["stop"]))
