from exercises.ex31_job_order import job_order


def test_empty_and_independent():
    assert job_order({}) == []
    assert job_order({"z": [], "a": []}) == ["z", "a"]


def test_ready_jobs_keep_their_place():
    jobs = {"fit": ["load"], "load": [], "log": []}
    assert job_order(jobs) == ["load", "log", "fit"]
    assert jobs["fit"] == ["load"]


def test_shared_prerequisite_and_join():
    jobs = {"end": ["x", "a"], "x": ["s"], "a": ["s"], "s": []}
    assert job_order(jobs) == ["s", "x", "a", "end"]


def test_cycle_in_one_group_invalidates_the_whole_order():
    assert job_order({"ok": [], "a": ["b"], "b": ["a"]}) is None
    assert job_order({"self": ["self"]}) is None


def test_long_dependency_chain():
    jobs = {str(i): [str(i - 1)] for i in range(1500, 0, -1)}
    jobs["0"] = []
    assert job_order(jobs) == [str(i) for i in range(1501)]
