"""Worked solution for 13 · Keep separate run histories."""


class RunHistory:
    def __init__(self):
        self.events = []

    def record(self, name):
        self.events.append(name)

    def snapshot(self):
        return tuple(self.events)
