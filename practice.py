"""Find the first unfinished exercise or run the checks for one exercise."""

import argparse
import io
import sys
import unittest


EXERCISES = (
    "ex01_function_defaults",
    "ex02_group_events",
    "ex03_stream_jsonl",
    "ex04_cache_trace",
    "ex05_slice_windows",
    "ex06_unpack_records",
    "ex07_keyword_options",
    "ex08_rank_results",
    "ex09_importable_cli",
    "ex10_text_files",
    "ex11_parse_errors",
    "ex12_managed_resource",
    "ex13_instance_state",
    "ex14_value_records",
    "ex15_repeatable_iterable",
    "ex16_merge_streams",
    "ex17_bracket_stack",
    "ex18_queue_paths",
    "ex19_lower_bound",
    "ex20_stable_priority_queue",
    "ex21_counters",
    "ex22_csv_records",
    "ex23_argparse",
    "ex24_run_report",
)


def run_checks(name):
    suite = unittest.defaultTestLoader.loadTestsFromName(f"tests.test_{name}")
    output = io.StringIO()
    result = unittest.TextTestRunner(stream=output, verbosity=2, failfast=True).run(suite)
    if result.testsRun == 0:
        raise RuntimeError(f"No checks found for {name}")
    return result.wasSuccessful(), output.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", nargs="?", type=int, choices=range(1, len(EXERCISES) + 1),
                        help="Run only this exercise, e.g. 2.")
    parser.add_argument("--list", action="store_true", help="Show the sequence of exercise files.")
    args = parser.parse_args()

    if args.list:
        for name in EXERCISES:
            print(f"exercises/{name}.py")
        return 0

    names = EXERCISES if args.number is None else [EXERCISES[args.number - 1]]
    for index, name in enumerate(names):
        passed, feedback = run_checks(name)
        if not passed:
            if args.number is None:
                print(f"Progress: {index}/{len(EXERCISES)} exercises complete.")
            print(f"Work on exercises/{name}.py")
            print(feedback.rstrip())
            return 1
        print(f"Passed exercises/{name}.py")
    if args.number is None:
        print(f"All {len(EXERCISES)} exercises pass.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
