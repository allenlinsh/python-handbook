import unittest

from exercises.ex01_function_defaults import collect_batch


class FunctionDefaultsTests(unittest.TestCase):
    def test_calls_without_buffer_keep_their_own_events(self):
        first = collect_batch(["open"])
        second = collect_batch(["close"])
        self.assertEqual(first, ["open"], "The second call changed the first result.")
        self.assertEqual(second, ["close"], "The new batch inherited an earlier event.")

    def test_empty_batches_are_independent(self):
        first = collect_batch([])
        second = collect_batch([])
        self.assertEqual(first, [])
        self.assertEqual(second, [])
        self.assertIsNot(first, second, "Two omitted buffers must produce different lists.")

    def test_empty_supplied_buffer_is_used_in_place(self):
        buffer = []
        result = collect_batch(["a", "b"], buffer)
        self.assertIs(result, buffer, "A supplied empty list is still the caller's buffer.")
        self.assertEqual(buffer, ["a", "b"])

    def test_append_preserves_previous_items_order_and_duplicates(self):
        buffer = ["prior"]
        result = collect_batch(iter(["b", "a", "b"]), buffer)
        self.assertIs(result, buffer)
        self.assertEqual(result, ["prior", "b", "a", "b"])


if __name__ == "__main__":
    unittest.main()
