import unittest

from exercises.ex20_stable_priority_queue import JobQueue


class PriorityQueueTests(unittest.TestCase):
    def test_lower_integer_runs_first(self):
        queue = JobQueue()
        for priority in (3, 0, -2):
            queue.push(priority, str(priority))
        self.assertEqual([queue.pop() for _ in range(3)], ["-2", "0", "3"])

    def test_fifo_ties_with_unorderable_payloads(self):
        queue = JobQueue()
        jobs = [{"id": "z"}, {"id": "a"}, object()]
        for job in jobs:
            queue.push(1, job)
        for job in jobs:
            self.assertIs(queue.pop(), job, "An equal priority preserves insertion order.")

    def test_arrivals_between_pops(self):
        queue = JobQueue()
        queue.push(4, "wait")
        queue.push(1, "first")
        queue.push(1, "second")
        self.assertEqual(queue.pop(), "first")
        queue.push(1, "third")
        queue.push(-1, "urgent")
        self.assertEqual([queue.pop() for _ in range(4)], ["urgent", "second", "third", "wait"])

    def test_instances_are_independent_and_empty_raises(self):
        first, second = JobQueue(), JobQueue()
        first.push(3, None)
        with self.assertRaises(IndexError):
            second.pop()
        self.assertIsNone(first.pop())
        with self.assertRaises(IndexError):
            first.pop()
