"""20 · Serve waiting jobs by priority

Build a min-priority queue with a heap. push(priority, payload) adds a job.
pop() returns the payload with the lowest integer priority. When priorities
tie, return jobs in insertion order. Payloads can be any object. Raise
IndexError on an empty pop. Each operation should take O(log n) time or less.

    q = JobQueue()
    q.push(3, {"id": "a"})
    q.push(1, {"id": "b"})
    # q.pop() returns {"id": "b"}

Predict the order if another job with priority 1 arrives before the first pop.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-20

Reading: https://docs.python.org/3/library/heapq.html#priority-queue-implementation-notes
"""


class JobQueue:
    def __init__(self):
        pass

    def push(self, priority, payload):
        raise NotImplementedError("Add a job to the queue.")

    def pop(self):
        raise NotImplementedError("Return the next payload.")
