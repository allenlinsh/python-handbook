import unittest

from exercises.ex05_slice_windows import context_window


class SliceWindowTests(unittest.TestCase):
    def test_center_and_zero_radius(self):
        self.assertEqual(context_window("abcdef", 3, 1), "cde")
        self.assertEqual(context_window((8, 5, 2), 1, 0), (5,),
                         "A zero-radius window contains the marked item.")

    def test_windows_clip_at_both_edges(self):
        self.assertEqual(context_window("abcd", 0, 2), "abc",
                         "A window that starts before the first item starts at zero.")
        self.assertEqual(context_window("abcd", 3, 1), "cd")
        self.assertEqual(context_window((1, 2), 0, 10), (1, 2))

    def test_list_result_can_be_edited_independently(self):
        items = ["a", "b", "c"]
        window = context_window(items, 1, 3)
        self.assertIsInstance(window, list)
        window.pop()
        self.assertEqual(items, ["a", "b", "c"], "The input list was modified.")

    def test_index_must_name_an_existing_item(self):
        for items, index in [([], 0), ([1, 2], -1), ([1, 2], 2)]:
            with self.subTest(items=items, index=index), self.assertRaises(IndexError):
                context_window(items, index, 0)

    def test_negative_radius(self):
        with self.assertRaises(ValueError):
            context_window("abc", 0, -1)
