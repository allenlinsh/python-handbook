"""Worked solution for 07 · Update named options."""

OMITTED = object()


def update_options(options, *, label=OMITTED, limit=OMITTED):
    updated = options.copy()
    if label is not OMITTED:
        updated["label"] = label
    if limit is not OMITTED:
        updated["limit"] = limit
    return updated
