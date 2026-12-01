"""24 · Compare two runs

A results file can omit cases that timed out. Compare two versions of a
policy on the same assigned case IDs. Compute gains and losses only when
both versions have a recorded outcome.

render_report(case_ids, path) reads a UTF-8 JSON array from path. Each entry
has a string "case", an "arm" ("before" or "after") and a boolean "won".
A case ID may appear once per arm. Raise ValueError for duplicate assigned
IDs, duplicate outcomes, unassigned IDs, unknown arms or non-boolean outcomes.
Assume the input is valid JSON with these three fields and string case IDs.

Return a JSON string containing:
- assigned: number of assigned cases.
- paired: number with results in both arms.
- gained: paired cases that changed from False to True.
- lost: paired cases that changed from True to False.
- missing_before and missing_after: lists of absent case IDs in sorted order.

Use sorted object keys, compact separators and one trailing newline so the
same inputs in a different order produce identical text.

Example: assign A and B. A loses before and wins after. B only wins after.
The report has assigned=2, paired=1, gained=1, lost=0 and missing_before=["B"].

https://docs.python.org/3/library/json.html#json.dumps
https://docs.python.org/3/tutorial/datastructures.html#dictionaries
"""


def render_report(case_ids, path):
    raise NotImplementedError("Read the results and report paired outcomes.")
