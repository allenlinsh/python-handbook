"""Worked solution for 09 · Import a command."""

import sys


def count_records(lines):
    return sum(1 for line in lines if line.strip())


if __name__ == "__main__":
    print(count_records(sys.stdin))
