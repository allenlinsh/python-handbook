import unittest

from exercises.ex17_bracket_stack import balanced


class BracketStackTests(unittest.TestCase):
    def test_empty_and_unrelated_text(self):
        for text in ("", "abc_123"):
            with self.subTest(text=text):
                self.assertIs(balanced(text), True)

    def test_mixed_nested_and_adjacent_pairs(self):
        self.assertIs(balanced("call({x: [1, (2)]}) and []"), True)

    def test_same_counts_can_cross(self):
        self.assertIs(balanced("([)]"), False, "Counts alone do not check nesting.")

    def test_unmatched_open_and_unmatched_close(self):
        for text in ("(", ")(", "[]}", "{[()]", 'print("]")'):
            with self.subTest(text=text):
                self.assertIs(balanced(text), False)

    def test_deep_nesting(self):
        self.assertIs(balanced("(" * 3000 + ")" * 3000), True)
