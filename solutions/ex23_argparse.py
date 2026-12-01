"""Worked solution for 23 · Parse report options."""

import argparse


def parse_options(argv):
    parser = argparse.ArgumentParser(description="Summarize a results file.")
    parser.add_argument("results_file")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("--include-missing", action="store_true")
    args = parser.parse_args(argv)
    if args.limit < 1:
        parser.error("--limit must be positive")
    return args
