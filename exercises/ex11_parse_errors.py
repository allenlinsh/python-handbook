"""11 · Give a parse error a location

Implement parse_counts(lines) to return a list of integer counts in order.
Parse each line with Python's base-ten integer conversion. On the first bad
line, raise CountParseError with its one-based number and the offending text
in the message. Include the original ValueError as its explicit cause so a
caller can inspect it. A blank line is invalid. Keep unrelated errors from
the input iterator unchanged.

Example: ["12", "nine"] fails on line 2 with "nine" in the message.
Use "line 2" as the location format.

https://docs.python.org/3/tutorial/errors.html#exception-chaining
"""


class CountParseError(ValueError):
    """The text on one input line could not be parsed as an integer."""


def parse_counts(lines):
    updated = []
    for num, line in enumerate(lines, start=1):
        try:
            parsed = int(line, 10)
        except ValueError as original:
            raise CountParseError(f"line {num}: {repr(line)}") from original
        updated.append(parsed)
    return updated
