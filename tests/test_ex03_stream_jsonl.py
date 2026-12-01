import pytest

from exercises.ex03_stream_jsonl import read_batches


def test_preserves_objects_and_final_partial_batch():
    lines = iter(['{"id":"a","flags":[1]}\n', '{"id":"b"}\n', '{"id":"c"}'])
    assert list(read_batches(lines, 2)) == [
        [{"id": "a", "flags": [1]}, {"id": "b"}],
        [{"id": "c"}],
    ]


def test_yields_when_one_batch_is_ready():
    observed = []

    def source():
        for line in ['{"x":1}', '{"x":2}', '{"x":3}']:
            observed.append(line)
            yield line

    batches = iter(read_batches(source(), 2))
    assert next(batches) == [{"x": 1}, {"x": 2}]
    assert len(observed) == 2, "Read only as far as the first full batch"


def test_empty_input_and_exact_multiple():
    assert list(read_batches([], 2)) == []
    assert list(read_batches(["{}", "{}"], 1)) == [[{}], [{}]]


@pytest.mark.parametrize("bad", ["{", "[]", "  \n"], ids=["malformed-json", "array", "blank"])
def test_invalid_line_identifies_its_position(bad):
    batches = iter(read_batches(["{}", "{}", bad], 2))
    assert next(batches) == [{}, {}]
    with pytest.raises(ValueError, match=r"(?i)\bline 3\b"):
        next(batches)


@pytest.mark.parametrize("size", [0, -1])
def test_nonpositive_batch_size(size):
    with pytest.raises(ValueError):
        list(read_batches([], size))
