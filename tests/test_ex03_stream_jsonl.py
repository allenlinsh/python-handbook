import unittest

from exercises.ex03_stream_jsonl import read_batches


class StreamJsonlTests(unittest.TestCase):
    def test_preserves_objects_and_final_partial_batch(self):
        lines = iter(['{"id":"a","flags":[1]}\n', '{"id":"b"}\n', '{"id":"c"}'])
        self.assertEqual(
            list(read_batches(lines, 2)),
            [[{"id": "a", "flags": [1]}, {"id": "b"}], [{"id": "c"}]],
        )

    def test_yields_when_one_batch_is_ready(self):
        observed = []

        def source():
            for line in ['{"x":1}', '{"x":2}', '{"x":3}']:
                observed.append(line)
                yield line

        batches = iter(read_batches(source(), 2))
        self.assertEqual(next(batches), [{"x": 1}, {"x": 2}])
        self.assertEqual(len(observed), 2, "Read only as far as the first full batch")

    def test_empty_input_and_exact_multiple(self):
        self.assertEqual(list(read_batches([], 2)), [])
        self.assertEqual(list(read_batches(['{}', '{}'], 1)), [[{}], [{}]])

    def test_invalid_line_identifies_its_position(self):
        for bad in ('{', '[]', '  \n'):
            with self.subTest(bad=bad):
                batches = iter(read_batches(['{}', '{}', bad], 2))
                self.assertEqual(next(batches), [{}, {}])
                with self.assertRaisesRegex(ValueError, r'(?i)\bline 3\b'):
                    next(batches)

    def test_nonpositive_batch_size(self):
        for size in (0, -1):
            with self.subTest(size=size), self.assertRaises(ValueError):
                list(read_batches([], size))
