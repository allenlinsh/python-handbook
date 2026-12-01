import unittest

from exercises.ex11_parse_errors import CountParseError, parse_counts


class ParseErrorsTests(unittest.TestCase):
    def test_returns_counts_in_input_order(self):
        self.assertEqual(parse_counts(iter([" 02\n", "-3", "+7"])), [2, -3, 7])
        self.assertEqual(parse_counts([]), [])

    def test_failure_contains_location_text_and_original_error(self):
        with self.assertRaises(CountParseError) as captured:
            parse_counts(["5", "3", "no-count", "last"])
        self.assertIn("line 3", str(captured.exception).lower())
        self.assertIn("no-count", str(captured.exception))
        self.assertIsInstance(captured.exception.__cause__, ValueError, "Preserve the original parse error.")

    def test_blank_line_is_an_error_and_stops_consumption(self):
        def lines():
            yield ""
            self.fail("Read past the first invalid line.")

        with self.assertRaisesRegex(CountParseError, r"(?i)line 1\b"):
            parse_counts(lines())

    def test_iterator_error_keeps_its_identity(self):
        original = ValueError("source failed")

        def lines():
            yield "6"
            raise original

        with self.assertRaises(ValueError) as captured:
            parse_counts(lines())
        self.assertIs(captured.exception, original)
