"""03 · Stream JSONL

A rollout log contains one JSON object per line. Group the objects into batches
as they arrive. With batch_size=2, three lines containing {"id": 1}, {"id": 2}
and {"id": 3} should produce two independent lists, of lengths 2 and 1.

Reading: https://docs.python.org/3/tutorial/classes.html#generators
         https://docs.python.org/3/tutorial/inputoutput.html#saving-structured-data-with-json
"""

import json


def read_batches(lines, batch_size):
    """Yield lists of parsed objects in input order, including a final partial list.

    Read the input once. Yield a full batch before reading the next line.
    Empty input yields nothing. For a nonpositive batch size, raise ValueError.
    For invalid JSON, a blank line or a non-object, raise ValueError with the
    one-based line number in the message (for example, "line 3").
    """
    if batch_size <= 0:
        raise ValueError("batch_size must be greater than 0")

    batch = []
    for line_num, line in enumerate(lines, start=1):
        try:
            record = json.loads(line)
        except json.JSONDecodeError as e:
            raise ValueError(f"line {line_num}: {e.msg}") from e
        if not isinstance(record, dict):
            raise ValueError(f"line {line_num}: expected a JSON object")
        batch.append(record)
        if len(batch) == batch_size:
            yield batch
            batch = []
    if batch:
        yield batch
