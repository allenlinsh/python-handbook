"""Worked solution for 31 · Order jobs by dependency."""

from collections import deque


def job_order(jobs):
    waiting = {job: len(required) for job, required in jobs.items()}
    dependents = {job: [] for job in jobs}
    for job, required in jobs.items():
        for earlier in required:
            dependents[earlier].append(job)

    ready = deque(job for job in jobs if waiting[job] == 0)
    order = []
    while ready:
        job = ready.popleft()
        order.append(job)
        for later in dependents[job]:
            waiting[later] -= 1
            if waiting[later] == 0:
                ready.append(later)
    return order if len(order) == len(jobs) else None
