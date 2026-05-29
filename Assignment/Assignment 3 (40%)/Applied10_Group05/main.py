"""
Start the MSSRB terminal application from the repository root.

The entry point adds src/ to sys.path so the project can be run with
`python main.py` without installing a package.
"""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from mssrb.boundary.terminal_app import TerminalApp  # noqa: E402


def main() -> None:
    """Create the terminal app with the repository data directory and run it."""
    app = TerminalApp(ROOT_DIR / "data")
    app.run()


if __name__ == "__main__":
    main()
