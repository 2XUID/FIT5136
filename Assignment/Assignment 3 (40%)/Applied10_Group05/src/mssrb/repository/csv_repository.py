"""
Provide the shared CSV persistence helper for MSSRB repositories.

The application uses CSV/text files under data/ only. This helper hides file
opening, header ordering, append-by-rewrite, and simple ID creation from the
domain repositories.
"""

import csv
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from uuid import uuid4


class CsvRepository:
    """
    Read and write dictionaries to one CSV file with a fixed schema.

    Higher-level repositories translate between entity objects and CSV rows.
    Business validation remains in services and validators, not in this helper.
    """

    def __init__(self, data_dir: Path, filename: str, fieldnames: list[str]) -> None:
        """
        Create a CSV helper for one file and schema.

        data_dir is the data folder, filename is the CSV file name, and
        fieldnames is the fixed column order used when writing rows.
        """
        self.data_dir = data_dir
        self.path = data_dir / filename
        self.fieldnames = fieldnames

    def read_rows(self) -> list[dict[str, str]]:
        """
        Return all rows from the CSV file, or an empty list before seeding.

        The returned dictionaries use the configured CSV headers as keys. This
        method reads from disk and does not create the file when it is missing.
        """
        if not self.path.exists():
            return []
        with self.path.open("r", newline="", encoding="utf-8") as handle:
            return list(csv.DictReader(handle))

    def write_rows(self, rows: list[dict[str, str]]) -> None:
        """
        Rewrite the CSV file with the configured field order.

        rows contains dictionaries to persist. Missing fields are written as
        blank cells, and the existing file is replaced after the new file is
        written successfully.
        """
        self.data_dir.mkdir(parents=True, exist_ok=True)
        temp_path: Path | None = None
        try:
            # Write to a temporary file first so a failed write does not leave
            # the real CSV half-written.
            with NamedTemporaryFile(
                "w",
                newline="",
                encoding="utf-8",
                dir=self.data_dir,
                prefix=f".{self.path.name}.",
                suffix=".tmp",
                delete=False,
            ) as handle:
                temp_path = Path(handle.name)
                writer = csv.DictWriter(handle, fieldnames=self.fieldnames)
                writer.writeheader()
                for row in rows:
                    writer.writerow({field: row.get(field, "") for field in self.fieldnames})
            os.replace(temp_path, self.path)
        except Exception:
            if temp_path and temp_path.exists():
                temp_path.unlink()
            raise

    def append_row(self, row: dict[str, str]) -> None:
        """
        Append one row by reading and rewriting the CSV file.

        row must use the configured schema keys. This method persists the
        updated row list to disk.
        """
        rows = self.read_rows()
        rows.append(row)
        self.write_rows(rows)

    @staticmethod
    def new_id(prefix: str) -> str:
        """
        Return a short unique ID with a domain-specific prefix.

        prefix is placed before a shortened UUID value to make saved IDs easier
        to identify in CSV files.
        """
        return f"{prefix}-{uuid4().hex[:10]}"
