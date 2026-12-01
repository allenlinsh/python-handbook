"""Worked solution for 15 · Traverse the same events twice."""


class EventSequence:
    def __init__(self, events):
        self.events = tuple(events)

    def __iter__(self):
        return iter(self.events)
