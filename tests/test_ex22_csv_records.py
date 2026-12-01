import io
import unittest

from exercises.ex22_csv_records import read_runs


class CsvRecordTests(unittest.TestCase):
    def test_columns_follow_header_and_ids_stay_text(self):
        source = io.StringIO('steps,run_id\r\n0,007\r\n12,"b,2"\r\n')
        self.assertEqual(read_runs(source), [("007", 0), ("b,2", 12)])

    def test_escaped_quote_and_multiline_id(self):
        source = io.StringIO('run_id,steps\n"trial ""A""\npart 2",10\n')
        self.assertEqual(read_runs(source), [('trial "A"\npart 2', 10)])

    def test_empty_table_and_bad_headers(self):
        self.assertEqual(read_runs(["run_id,steps\n"]), [])
        for header in ("", "run_id", "steps,steps", "run_id,steps,extra"):
            with self.subTest(header=header), self.assertRaises(ValueError):
                read_runs(io.StringIO(header))

    def test_invalid_record_number_counts_logical_records(self):
        for bad_row in ("", "missing", ",3", "a,no", "b,-1", "a,4,extra"):
            rows = io.StringIO('run_id,steps\n"two\nlines",5\n' + bad_row + '\n')
            with self.subTest(row=bad_row), self.assertRaisesRegex(ValueError, r"\brecord 3\b"):
                read_runs(rows)
