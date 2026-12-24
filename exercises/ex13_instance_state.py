"""13 · Keep separate run histories

Each RunHistory holds the event names for one run. The starter mixes events
from different runs. Predict the two snapshots before editing:

    a, b = RunHistory(), RunHistory()
    a.record("started")
    a.snapshot(), b.snapshot()

"started" "started"

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-13

Fix RunHistory. A new history starts empty. record(name) appends one string.
snapshot() returns a tuple of events in insertion order, including repeats.
Later writes must leave previously returned snapshots unchanged.

https://docs.python.org/3/tutorial/classes.html#class-and-instance-variables
"""


class RunHistory:
    def __init__(self):
        self.events = []

    def record(self, name):
        self.events.append(name)

    def snapshot(self):
        return tuple(self.events)
