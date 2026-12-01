"""Worked solution for 20 · Serve waiting jobs by priority."""

import heapq


class JobQueue:
    def __init__(self):
        self.jobs = []
        self.next_id = 0

    def push(self, priority, payload):
        heapq.heappush(self.jobs, (priority, self.next_id, payload))
        self.next_id += 1

    def pop(self):
        _, _, payload = heapq.heappop(self.jobs)
        return payload
