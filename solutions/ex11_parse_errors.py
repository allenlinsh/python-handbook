"""Worked solution for 11 · Give a parse error a location."""


class CountParseError(ValueError):
    """The text on one input line could not be parsed as an integer."""


def parse_counts(lines):
    counts = []
    for number, line in enumerate(lines, start=1):
        try:
            count = int(line, 10)
        except ValueError as error:
            raise CountParseError(f"line {number}: {line!r}") from error
        counts.append(count)
    return counts
