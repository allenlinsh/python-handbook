"""Worked solution for 10 · Copy a text manifest."""


def copy_manifest(source, destination):
    count = 0
    with source.open(encoding="utf-8") as reader:
        with destination.open("w", encoding="utf-8", newline="\n") as writer:
            for line in reader:
                writer.write(line.removesuffix("\n") + "\n")
                count += 1
    return count
