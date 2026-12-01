from pathlib import Path
import subprocess
import sys

from exercises.ex09_importable_cli import count_records


ROOT = Path(__file__).resolve().parents[1]
MODULE = "exercises.ex09_importable_cli"


def test_callable_counts_nonblank_records():
    assert count_records(iter(["", "one\n", " \t\n", " two "])) == 2
    assert count_records([]) == 0


def test_python_m_reads_stdin_and_prints_one_count():
    run = subprocess.run(
        [sys.executable, "-m", MODULE], input="one\n \n\ttwo\n",
        text=True, capture_output=True, cwd=ROOT, timeout=5,
    )
    assert run.returncode == 0, run.stderr
    assert run.stdout == "2\n", "Running the module should print the count."
    assert run.stderr == ""


def test_import_preserves_input_and_produces_no_output():
    code = f"import sys; import {MODULE}; print(sys.stdin.read(), end='')"
    run = subprocess.run(
        [sys.executable, "-c", code], input="still here\n",
        text=True, capture_output=True, cwd=ROOT, timeout=5,
    )
    assert run.returncode == 0, run.stderr
    assert run.stdout == "still here\n", "Import should leave the input unread."
    assert run.stderr == ""
