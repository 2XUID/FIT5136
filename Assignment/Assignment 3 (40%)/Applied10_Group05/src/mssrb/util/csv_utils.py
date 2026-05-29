"""Provide small helpers for CSV-backed MSSRB persistence."""

from pathlib import Path

CSV_FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")


def ensure_directory(path: Path) -> None:
    """
    Create a directory tree before CSV files are written.

    path is the directory to create. Existing directories are left unchanged.
    """
    path.mkdir(parents=True, exist_ok=True)


def safe_csv_text(value: str) -> str:
    """
    Neutralise spreadsheet formulas in free-text CSV cells.

    value is returned unchanged unless it starts with a spreadsheet formula
    prefix. In that case, the returned text is prefixed with an apostrophe.
    """
    if value and value[0] in CSV_FORMULA_PREFIXES:
        return f"'{value}"
    return value
