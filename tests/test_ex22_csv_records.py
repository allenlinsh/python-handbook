import io

import pytest

from exercises.ex22_csv_records import read_runs


def test_columns_follow_header_and_ids_stay_text():
    source = io.StringIO('steps,run_id\r\n0,007\r\n12,"b,2"\r\n')
    assert read_runs(source) == [("007", 0), ("b,2", 12)]


def test_escaped_quote_and_multiline_id():
    source = io.StringIO('run_id,steps\n"trial ""A""\npart 2",10\n')
    assert read_runs(source) == [('trial "A"\npart 2', 10)]


def test_empty_table():
    assert read_runs(["run_id,steps\n"]) == []


@pytest.mark.parametrize("header", ["", "run_id", "steps,steps", "run_id,steps,extra"])
def test_rejects_bad_header(header):
    with pytest.raises(ValueError):
        read_runs(io.StringIO(header))


@pytest.mark.parametrize("bad_row", ["", "missing", ",3", "a,no", "b,-1", "a,4,extra"])
def test_invalid_record_number_counts_logical_records(bad_row):
    rows = io.StringIO('run_id,steps\n"two\nlines",5\n' + bad_row + '\n')
    with pytest.raises(ValueError, match=r"\brecord 3\b"):
        read_runs(rows)
