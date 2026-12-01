from exercises.ex13_instance_state import RunHistory


def test_new_run_has_no_other_runs_events():
    first = RunHistory()
    first.record("started")
    second = RunHistory()
    assert second.snapshot() == (), "A new run inherited events."


def test_interleaved_writes_stay_in_their_own_runs():
    first, second = RunHistory(), RunHistory()
    first.record("a")
    second.record("b")
    first.record("c")
    assert first.snapshot() == ("a", "c")
    assert second.snapshot() == ("b",)


def test_snapshot_preserves_order_and_repeated_events():
    history = RunHistory()
    for event in ["start", "retry", "retry", "end"]:
        history.record(event)
    assert history.snapshot() == ("start", "retry", "retry", "end")


def test_previous_snapshot_stays_unchanged():
    history = RunHistory()
    history.record("start")
    earlier = history.snapshot()
    history.record("end")
    assert earlier == ("start",)
    assert history.snapshot() == ("start", "end")
