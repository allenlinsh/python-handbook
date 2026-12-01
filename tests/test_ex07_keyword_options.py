import unittest

from exercises.ex07_keyword_options import update_options


class KeywordOptionsTests(unittest.TestCase):
    def test_omitted_keys_keep_their_previous_state(self):
        original = {"limit": 2, "seed": 9}
        result = update_options(original)
        self.assertEqual(result, original, "An omitted label must stay absent.")
        self.assertIsNot(result, original, "Return a new dictionary, even with no changes.")

    def test_setting_none_clears_only_that_option(self):
        original = {"label": "dev", "limit": 3, "seed": 6}
        self.assertEqual(update_options(original, limit=None),
                         {"label": "dev", "limit": None, "seed": 6})
        self.assertEqual(update_options(original, label=None),
                         {"label": None, "limit": 3, "seed": 6})
        self.assertEqual(original, {"label": "dev", "limit": 3, "seed": 6})

    def test_falsy_values_and_new_keys(self):
        self.assertEqual(update_options({}, limit=0, label=""), {"label": "", "limit": 0})
        self.assertEqual(update_options({}, label=None), {"label": None})

    def test_options_require_keywords(self):
        for args in [({}, "test"), ({}, "test", 4)]:
            with self.subTest(args=args), self.assertRaises(TypeError):
                update_options(*args)
