"""Worked solution for 05 · Slice a window."""


def context_window(items, index, radius):
    if radius < 0:
        raise ValueError("radius must be nonnegative")
    if not 0 <= index < len(items):
        raise IndexError("index outside the sequence")
    start = max(0, index - radius)
    return items[start:index + radius + 1]
