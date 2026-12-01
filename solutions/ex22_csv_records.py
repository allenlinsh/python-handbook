"""Worked solution for 22 · Read a CSV results table."""

import csv


def read_runs(lines):
    records = csv.reader(lines)
    header = next(records, [])
    if sorted(header) != ["run_id", "steps"]:
        raise ValueError("expected run_id and steps headers")
    id_index = header.index("run_id")
    steps_index = header.index("steps")

    runs = []
    for number, fields in enumerate(records, 2):
        if len(fields) != 2 or not fields[id_index]:
            raise ValueError(f"record {number}: expected a run ID and step count")
        try:
            steps = int(fields[steps_index])
        except ValueError as error:
            raise ValueError(f"record {number}: step count must be an integer") from error
        if steps < 0:
            raise ValueError(f"record {number}: step count must be nonnegative")
        runs.append((fields[id_index], steps))
    return runs
