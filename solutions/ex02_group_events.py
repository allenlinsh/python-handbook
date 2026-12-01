"""Use an ordered list for each workspace and a set to detect repeated pairs."""


def group_events(events):
    grouped = {}
    seen = set()
    for workspace, event_id in events:
        key = (workspace, event_id)
        if key in seen:
            continue
        seen.add(key)
        grouped.setdefault(workspace, []).append(event_id)
    return grouped
