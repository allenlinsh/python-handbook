import pytest

from exercises.ex11_parse_errors import CountParseError, parse_counts


def test_returns_counts_in_input_order():
    assert parse_counts(iter([" 02\n", "-3", "+7"])) == [2, -3, 7]
    assert parse_counts([]) == []


def test_failure_contains_location_text_and_original_error():
    with pytest.raises(CountParseError) as captured:
        parse_counts(["5", "3", "no-count", "last"])
    error = captured.value
    assert "line 3" in str(error).lower()
    assert "no-count" in str(error)
    assert isinstance(error.__cause__, ValueError), "Preserve the original parse error."


def test_blank_line_is_an_error_and_stops_consumption():
    def lines():
        yield ""
        pytest.fail("Read past the first invalid line.")

    with pytest.raises(CountParseError, match=r"(?i)line 1\b"):
        parse_counts(lines())


def test_iterator_error_keeps_its_identity():
    original = ValueError("source failed")

    def lines():
        yield "6"
        raise original

    with pytest.raises(ValueError) as captured:
        parse_counts(lines())
    assert captured.value is original
