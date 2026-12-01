"""Function defaults are evaluated when Python defines the function."""


def collect_batch(events, buffer=None):
    if buffer is None:
        buffer = []
    buffer.extend(events)
    return buffer
