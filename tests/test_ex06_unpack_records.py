import pytest

from exercises.ex06_unpack_records import unpack_record


def test_required_fields_only():
    assert unpack_record(("run1", 0)) == ("run1", 0, []), "Two fields already make a complete measurement."


def test_tags_keep_order_and_repetitions():
    fields = ["run2", -1.5, "cpu", "quick", "cpu"]
    assert unpack_record(fields) == ("run2", -1.5, ["cpu", "quick", "cpu"])
    assert fields == ["run2", -1.5, "cpu", "quick", "cpu"]


def test_input_can_be_an_iterator():
    assert unpack_record(iter(["r", 4, "held-out"])) == ("r", 4, ["held-out"])


@pytest.mark.parametrize("fields", [[], ["run0"]])
def test_too_few_fields(fields):
    with pytest.raises(ValueError):
        unpack_record(iter(fields))
