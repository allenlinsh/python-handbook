"""Worked solution for 03 · Stream JSONL."""

import json


def read_batches(lines, batch_size):
    if batch_size <= 0:
        raise ValueError("batch_size must be positive")

    batch = []
    for number, line in enumerate(lines, start=1):
        try:
            record = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"line {number}: {exc.msg}") from exc
        if not isinstance(record, dict):
            raise ValueError(f"line {number}: expected a JSON object")
        batch.append(record)
        if len(batch) == batch_size:
            yield batch
            batch = []
    if batch:
        yield batch
