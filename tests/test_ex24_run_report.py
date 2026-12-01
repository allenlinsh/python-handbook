import json

import pytest

from exercises.ex24_run_report import render_report


def compare(path, roster, rows):
    records = [{"case": case, "arm": arm, "won": won} for case, arm, won in rows]
    path.write_text(json.dumps(records, ensure_ascii=False), encoding="utf-8")
    return render_report(iter(roster), path)


def test_pairs_by_case_and_keeps_both_missing_lists(tmp_path):
    roster = ["e", "c", "a", "f", "d", "b", "g"]
    rows = [
        ("d", "after", True), ("c", "before", True), ("a", "after", True),
        ("b", "after", False), ("a", "before", False), ("b", "before", True),
        ("c", "after", True), ("f", "before", False), ("g", "before", False),
        ("g", "after", False),
    ]
    expected = (
        '{"assigned":7,"gained":1,"lost":1,"missing_after":["e","f"],'
        '"missing_before":["d","e"],"paired":4}\n'
    )
    assert compare(tmp_path / "résultats.json", roster, rows) == expected
    assert compare(tmp_path / "résultats-reversed.json", reversed(roster), reversed(rows)) == expected


def test_empty_roster_and_no_results(tmp_path):
    empty = json.loads(compare(tmp_path / "résultats.json", [], []))
    assert empty == {
        "assigned": 0, "paired": 0, "gained": 0, "lost": 0,
        "missing_before": [], "missing_after": [],
    }
    missing = json.loads(compare(tmp_path / "résultats-missing.json", ["雪", "a"], []))
    assert missing["missing_after"] == ["a", "雪"]
    assert missing["missing_before"] == ["a", "雪"]
    assert missing["paired"] == 0


def test_a_missing_baseline_is_not_a_gain(tmp_path):
    rows = [("a", "after", True), ("b", "before", True)]
    report = json.loads(compare(tmp_path / "résultats.json", ["a", "b"], rows))
    assert [report["paired"], report["gained"], report["lost"]] == [0, 0, 0]


@pytest.mark.parametrize(
    ("roster", "rows"),
    [
        pytest.param(["a", "a"], [], id="duplicate-assignment"),
        pytest.param(["a"], [("a", "after", True), ("a", "after", False)], id="duplicate-outcome"),
        pytest.param(["a"], [("x", "before", False)], id="unassigned-case"),
        pytest.param(["a"], [("a", "other", True)], id="unknown-arm"),
        pytest.param(["a"], [("a", "after", 1)], id="non-boolean-outcome"),
    ],
)
def test_rejects_bad_assignments_or_outcomes(tmp_path, roster, rows):
    with pytest.raises(ValueError):
        compare(tmp_path / "résultats.json", roster, rows)
