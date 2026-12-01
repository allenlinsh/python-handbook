import unittest

from exercises.ex15_repeatable_iterable import EventSequence


class EventSequenceTests(unittest.TestCase):
    def test_independent_iterators_can_be_interleaved(self):
        events = EventSequence(["a", "b", "c"])
        first, second = iter(events), iter(events)
        self.assertEqual(next(first), "a")
        self.assertEqual(next(first), "b")
        self.assertEqual(next(second), "a", "The second traversal must start at the beginning.")
        self.assertEqual(list(first), ["c"])
        self.assertEqual(list(second), ["b", "c"])

    def test_one_pass_input_supports_multiple_complete_traversals(self):
        events = EventSequence(iter(["a", "a", "b"]))
        self.assertEqual(list(events), ["a", "a", "b"])
        self.assertEqual(list(events), ["a", "a", "b"])

    def test_snapshot_survives_changes_to_source(self):
        source = ["before"]
        events = EventSequence(source)
        source[:] = ["after"]
        self.assertEqual(list(events), ["before"])

    def test_exhausted_and_empty_iterators(self):
        iterator = iter(EventSequence(["only"]))
        self.assertEqual(next(iterator), "only")
        with self.assertRaises(StopIteration):
            next(iterator)
        with self.assertRaises(StopIteration):
            next(iterator)
        self.assertEqual(list(EventSequence([])), [])
