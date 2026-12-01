"""23 · Parse report options

Implement parse_options(argv) with argparse. Return a Namespace with four
fields. The required positional argument results_file is a path string.
--limit is a positive integer (default 10). --format accepts text or json
(default text). --include-missing sets include_missing to True (default False).

Parse the explicit list of arguments. Keep argparse's normal behavior for
invalid input: write an error to stderr and exit with status 2. Parsing must
work even if the file named by results_file does not exist.

Example: parse_options(["x.csv", "--limit", "2"]).limit == 2

https://docs.python.org/3/howto/argparse.html
"""


def parse_options(argv):
    raise NotImplementedError("Define and validate the report options.")
