from dataclasses import FrozenInstanceError, fields, is_dataclass

import pytest

from exercises.ex14_value_records import RunKey


def test_dataclass_fields_and_construction():
    assert is_dataclass(RunKey), "Represent each run key with a dataclass."
    assert [field.name for field in fields(RunKey)] == ["scenario", "seed"]
    key = RunKey(seed=0, scenario="cave")
    assert (key.scenario, key.seed) == ("cave", 0)


def test_each_field_contributes_to_equality():
    key = RunKey("cave", 2)
    assert key == RunKey("cave", 2)
    assert key != RunKey("hill", 2)
    assert key != RunKey("cave", 3)


def test_reconstructed_key_retrieves_and_updates_one_entry():
    results = {RunKey("cave", 2): 7, RunKey("hill", 2): 1}
    results[RunKey("cave", 2)] += 1
    assert results == {RunKey("cave", 2): 8, RunKey("hill", 2): 1}


@pytest.mark.parametrize(("field", "value"), [("scenario", "changed"), ("seed", 9)])
def test_both_fields_resist_assignment(field, value):
    key = RunKey("cave", 2)
    with pytest.raises(FrozenInstanceError):
        setattr(key, field, value)
    assert key == RunKey("cave", 2)
