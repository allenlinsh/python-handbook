from pathlib import Path
import subprocess
import sys
import unittest

from exercises.ex09_importable_cli import count_records


ROOT = Path(__file__).resolve().parents[1]
MODULE = "exercises.ex09_importable_cli"


class ImportableCommandTests(unittest.TestCase):
    def test_callable_counts_nonblank_records(self):
        self.assertEqual(count_records(iter(["", "one\n", " \t\n", " two "])), 2)
        self.assertEqual(count_records([]), 0)

    def test_python_m_reads_stdin_and_prints_one_count(self):
        run = subprocess.run(
            [sys.executable, "-m", MODULE], input="one\n \n\ttwo\n",
            text=True, capture_output=True, cwd=ROOT, timeout=5,
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(run.stdout, "2\n", "Running the module should print the count.")
        self.assertEqual(run.stderr, "")

    def test_import_preserves_input_and_produces_no_output(self):
        code = f"import sys; import {MODULE}; print(sys.stdin.read(), end='')"
        run = subprocess.run(
            [sys.executable, "-c", code], input="still here\n",
            text=True, capture_output=True, cwd=ROOT, timeout=5,
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(run.stdout, "still here\n", "Import should leave the input unread.")
        self.assertEqual(run.stderr, "")
