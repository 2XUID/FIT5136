"""Cover CSV persistence integrity behaviour."""

from unittest.mock import patch

from test_utils import MSSRBTestCase

from mssrb.repository.csv_repository import CsvRepository


class CsvRepositoryTests(MSSRBTestCase):
    """Verify CSV writes remain usable and preserve existing data on failure."""

    def test_write_rows_uses_replaceable_temp_file_and_cleans_up_after_failure(self):
        """Ensure failed atomic replacement does not corrupt the existing CSV."""
        repository = CsvRepository(self.data_dir, "sample.csv", ["id", "name"])
        repository.write_rows([{"id": "original", "name": "Original"}])

        with patch("mssrb.repository.csv_repository.os.replace", side_effect=RuntimeError("replace failed")):
            with self.assertRaises(RuntimeError):
                repository.write_rows([{"id": "new", "name": "New"}])

        self.assertEqual(repository.read_rows(), [{"id": "original", "name": "Original"}])
        self.assertEqual(list(self.data_dir.glob(".sample.csv.*.tmp")), [])
