r"""10 · Copy a text manifest

Implement copy_manifest(source, destination) for two different pathlib.Path
objects. Read a UTF-8 text file line by line. Write the same text in UTF-8 to
the destination with one LF after every line, even an unterminated last line.
Keep blank lines, spaces and non-English text. An empty source yields an empty
destination. Replace old destination contents, close both files and return the
number of lines copied. The destination's parent directory already exists.
If the source does not exist, raise FileNotFoundError without creating the destination.

Example: a source containing "北\r\n\r\n南" yields "北\n\n南\n" and returns 3.
A line can end in LF, CRLF or CR.

https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
"""


def copy_manifest(source, destination):
    lines_copied = 0
    with source.open("r", encoding="utf-8") as input_file:
        with destination.open("w", encoding="utf-8", newline="\n") as output_file:
            for line in input_file:
                if not line.endswith("\n"):
                    line += "\n"
                output_file.write(line)
                lines_copied += 1
    return lines_copied
