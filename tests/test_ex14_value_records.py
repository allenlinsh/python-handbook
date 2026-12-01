import unittest
from dataclasses import FrozenInstanceError, fields, is_dataclass

from exercises.ex14_value_records import RunKey


class RunKeyTests(unittest.TestCase):
    def test_dataclass_fields_and_construction(self):
        self.assertTrue(is_dataclass(RunKey), "Represent each run key with a dataclass.")
        self.assertEqual([field.name for field in fields(RunKey)], ["scenario", "seed"])
        key = RunKey(seed=0, scenario="cave")
        self.assertEqual((key.scenario, key.seed), ("cave", 0))

    def test_each_field_contributes_to_equality(self):
        key = RunKey("cave", 2)
        self.assertEqual(key, RunKey("cave", 2))
        self.assertNotEqual(key, RunKey("hill", 2))
        self.assertNotEqual(key, RunKey("cave", 3))

    def test_reconstructed_key_retrieves_and_updates_one_entry(self):
        results = {RunKey("cave", 2): 7, RunKey("hill", 2): 1}
        results[RunKey("cave", 2)] += 1
        self.assertEqual(results, {RunKey("cave", 2): 8, RunKey("hill", 2): 1})

    def test_both_fields_resist_assignment(self):
        for field, value in [("scenario", "changed"), ("seed", 9)]:
            with self.subTest(field=field):
                key = RunKey("cave", 2)
                with self.assertRaises(FrozenInstanceError):
                    setattr(key, field, value)
                self.assertEqual(key, RunKey("cave", 2))
