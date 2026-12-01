import argparse

import pytest

from exercises.ex23_argparse import parse_options


def test_defaults_for_path():
    args = parse_options(["missing/results.csv"])
    assert isinstance(args, argparse.Namespace)
    assert vars(args) == {
        "results_file": "missing/results.csv", "limit": 10,
        "format": "text", "include_missing": False,
    }


def test_can_override_each_option():
    args = parse_options(["--format", "json", "--include-missing", "batch 1.csv", "--limit", "2"])
    assert vars(args) == {
        "results_file": "batch 1.csv", "limit": 2,
        "format": "json", "include_missing": True,
    }


@pytest.mark.parametrize(
    "argv",
    [
        pytest.param([], id="missing-path"),
        pytest.param(["p", "--format", "raw"], id="unknown-format"),
        pytest.param(["p", "--limit", "two"], id="non-integer-limit"),
        pytest.param(["p", "--limit", "0"], id="zero-limit"),
        pytest.param(["p", "--limit", "-1"], id="negative-limit"),
        pytest.param(["p", "--unknown"], id="unknown-option"),
    ],
)
def test_invalid_arguments_report_status_and_error(argv, capsys):
    with pytest.raises(SystemExit) as failure:
        parse_options(argv)
    assert failure.value.code == 2
    assert capsys.readouterr().err.strip(), "Explain the invalid arguments on stderr."
