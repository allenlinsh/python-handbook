import argparse
from contextlib import redirect_stderr
import io
import unittest

from exercises.ex23_argparse import parse_options


class ReportOptionsTests(unittest.TestCase):
    def test_defaults_for_path(self):
        args = parse_options(["missing/results.csv"])
        self.assertIsInstance(args, argparse.Namespace)
        self.assertEqual(vars(args), {
            "results_file": "missing/results.csv", "limit": 10,
            "format": "text", "include_missing": False,
        })

    def test_can_override_each_option(self):
        args = parse_options(["--format", "json", "--include-missing", "batch 1.csv", "--limit", "2"])
        self.assertEqual(vars(args), {
            "results_file": "batch 1.csv", "limit": 2,
            "format": "json", "include_missing": True,
        })

    def test_invalid_arguments_report_status_and_error(self):
        for argv in ([], ["p", "--format", "raw"], ["p", "--limit", "two"],
                     ["p", "--limit", "0"], ["p", "--limit", "-1"], ["p", "--unknown"]):
            error_output = io.StringIO()
            with self.subTest(argv=argv), redirect_stderr(error_output):
                with self.assertRaises(SystemExit) as failure:
                    parse_options(argv)
                self.assertEqual(failure.exception.code, 2)
                self.assertTrue(error_output.getvalue().strip(), "Explain the invalid arguments on stderr.")
