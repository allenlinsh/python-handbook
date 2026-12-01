import unittest

from exercises.ex06_unpack_records import unpack_record


class UnpackRecordTests(unittest.TestCase):
    def test_required_fields_only(self):
        self.assertEqual(unpack_record(("run1", 0)), ("run1", 0, []),
                         "Two fields already make a complete measurement.")

    def test_tags_keep_order_and_repetitions(self):
        fields = ["run2", -1.5, "cpu", "quick", "cpu"]
        self.assertEqual(unpack_record(fields), ("run2", -1.5, ["cpu", "quick", "cpu"]))
        self.assertEqual(fields, ["run2", -1.5, "cpu", "quick", "cpu"])

    def test_input_can_be_an_iterator(self):
        self.assertEqual(unpack_record(iter(["r", 4, "held-out"])), ("r", 4, ["held-out"]))

    def test_too_few_fields(self):
        for fields in ([], ["run0"]):
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                unpack_record(iter(fields))
