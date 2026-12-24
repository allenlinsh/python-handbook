"""02 · Group events

Implement group_events. Each input pair is (workspace, event_id), both strings.
Return a dictionary mapping each workspace to a list of its event IDs.
Keep workspaces and each workspace's IDs in order of first appearance.
Ignore repeated IDs within the same workspace. The same ID in two different
workspaces belongs in both lists. The input can be a one-pass iterable.

    group_events([("blue", "7"), ("red", "7"), ("blue", "7")])
    # {"blue": ["7"], "red": ["7"]}

Read the Python tutorial, §§5.4–5.5, Sets and Dictionaries.
https://docs.python.org/3/tutorial/datastructures.html#sets
"""


def group_events(events):
    mapping: dict[str, dict[str, dict]] = {}
    for key, val in events:
        if key not in mapping:
            mapping[key] = dict()
        mapping[key][val] = None
    return {k: list(v) for k, v in mapping.items()}
