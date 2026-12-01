"""Worked solution for 06 · Unpack a record."""


def unpack_record(fields):
    run_id, score, *tags = fields
    return run_id, score, tags
