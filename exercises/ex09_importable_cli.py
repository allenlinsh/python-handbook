"""09 · Import a command

Build a command that counts nonblank lines. Running this module with the input
"north", a blank line, then "south" should print 2 followed by a newline.

Implement count_records(lines) for any iterable of strings. Ignore lines made
entirely of whitespace. When run with python3 -m exercises.ex09_importable_cli,
read standard input and print only the count. Importing the module must neither
consume input nor print. Try importing it and running it as a command.

https://docs.python.org/3/tutorial/modules.html#executing-modules-as-scripts
"""

from io import StringIO
import sys


def count_records(lines):
    count = 0
    for line in lines:
        if StringIO(line).readline().strip() != "":
            count += 1
    return count


def count_records_alt(lines):
    count = 0
    for line in lines:
        if line.strip() != "":
            count += 1
    return count


# Add the command entry point here.
if __name__ == "__main__":
    print(count_records(sys.stdin))
