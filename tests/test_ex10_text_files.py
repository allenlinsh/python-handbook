from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from exercises.ex10_text_files import copy_manifest


class TextManifestTests(unittest.TestCase):
    def check_copy(self, raw, expected, line_count):
        with TemporaryDirectory() as temp:
            source = Path(temp) / "input.txt"
            destination = Path(temp) / "output.txt"
            source.write_bytes(raw)
            destination.write_bytes(b"old contents that should disappear\n")
            self.assertEqual(copy_manifest(source, destination), line_count)
            self.assertEqual(destination.read_bytes(), expected, "Compare the exact UTF-8 bytes.")
            self.assertEqual(source.read_bytes(), raw, "Keep the source unchanged.")

    def test_mixed_line_endings_and_utf8(self):
        self.check_copy("北\r\n南\r東\n西".encode(), "北\n南\n東\n西\n".encode(), 4)

    def test_preserves_whitespace_and_blanks(self):
        self.check_copy(b"  a  \n\n\tb\t\r\n", b"  a  \n\n\tb\t\n", 3)

    def test_empty_file_truncates_existing_destination(self):
        self.check_copy(b"", b"", 0)

    def test_missing_source_does_not_create_destination(self):
        with TemporaryDirectory() as temp:
            directory = Path(temp)
            with self.assertRaises(FileNotFoundError):
                copy_manifest(directory / "missing", directory / "copy")
            self.assertFalse((directory / "copy").exists())
