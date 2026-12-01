import unittest

from exercises.ex13_instance_state import RunHistory


class RunHistoryTests(unittest.TestCase):
    def test_new_run_has_no_other_runs_events(self):
        first = RunHistory()
        first.record("started")
        second = RunHistory()
        self.assertEqual(second.snapshot(), (), "A new run inherited events.")

    def test_interleaved_writes_stay_in_their_own_runs(self):
        first, second = RunHistory(), RunHistory()
        first.record("a")
        second.record("b")
        first.record("c")
        self.assertEqual(first.snapshot(), ("a", "c"))
        self.assertEqual(second.snapshot(), ("b",))

    def test_snapshot_preserves_order_and_repeated_events(self):
        history = RunHistory()
        for event in ["start", "retry", "retry", "end"]:
            history.record(event)
        self.assertEqual(history.snapshot(), ("start", "retry", "retry", "end"))

    def test_previous_snapshot_stays_unchanged(self):
        history = RunHistory()
        history.record("start")
        earlier = history.snapshot()
        history.record("end")
        self.assertEqual(earlier, ("start",))
        self.assertEqual(history.snapshot(), ("start", "end"))
