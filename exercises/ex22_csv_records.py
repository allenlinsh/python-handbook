r"""22 · Read a CSV results table

Implement read_runs(lines). The first CSV record must contain the two headers
run_id and steps, in either order. Each following record must have exactly two
fields: a nonempty run ID and a nonnegative integer step count. Return a list
of (run_id, steps) tuples in file order. Preserve the run ID as written.

Assume valid CSV quoting. Quoted IDs can contain commas, quotes or newlines.
Raise ValueError for an invalid or missing header. For an invalid data record,
raise ValueError with "record N" in the message, counting the header as 1.
A header without data returns an empty list.

Example: read_runs(['steps,run_id\n', '4,"trial, A"\n']) == [("trial, A", 4)]

https://docs.python.org/3/library/csv.html#csv.reader
"""


def read_runs(lines):
    raise NotImplementedError("Read and validate the CSV records.")
