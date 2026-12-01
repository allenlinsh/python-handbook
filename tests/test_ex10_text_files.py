import pytest

from exercises.ex10_text_files import copy_manifest


@pytest.mark.parametrize(
    ("raw", "expected", "line_count"),
    [
        pytest.param(
            "北\r\n南\r東\n西".encode(), "北\n南\n東\n西\n".encode(), 4,
            id="mixed-line-endings-and-utf8",
        ),
        pytest.param(
            b"  a  \n\n\tb\t\r\n", b"  a  \n\n\tb\t\n", 3,
            id="preserves-whitespace-and-blanks",
        ),
        pytest.param(b"", b"", 0, id="empty-file-truncates-existing-destination"),
    ],
)
def test_copy_manifest(tmp_path, raw, expected, line_count):
    source = tmp_path / "input.txt"
    destination = tmp_path / "output.txt"
    source.write_bytes(raw)
    destination.write_bytes(b"old contents that should disappear\n")
    assert copy_manifest(source, destination) == line_count
    assert destination.read_bytes() == expected, "Compare the exact UTF-8 bytes."
    assert source.read_bytes() == raw, "Keep the source unchanged."


def test_missing_source_does_not_create_destination(tmp_path):
    destination = tmp_path / "copy"
    with pytest.raises(FileNotFoundError):
        copy_manifest(tmp_path / "missing", destination)
    assert not destination.exists()
