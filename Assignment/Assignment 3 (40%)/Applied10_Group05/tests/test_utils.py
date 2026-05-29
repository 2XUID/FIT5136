"""Provide shared deterministic test setup for MSSRB unit tests."""

import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from mssrb.app import build_app_context  # noqa: E402
from mssrb.util.clock import FixedClock  # noqa: E402

FIXED_NOW = datetime(2026, 5, 1, 9, 0, 0)


class MSSRBTestCase(unittest.TestCase):
    """Create isolated CSV storage and a fixed clock for each test."""

    def setUp(self) -> None:
        """Build a fresh application context without demo activity."""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_dir = Path(self.temp_dir.name)
        self.clock = FixedClock(FIXED_NOW)
        self.context = build_app_context(self.data_dir, self.clock, include_demo_activity=False)

    def tearDown(self) -> None:
        """Delete temporary CSV files after each test."""
        self.temp_dir.cleanup()

    def login_student1(self):
        """Return the first seeded student account."""
        return self.context.auth_controller.login("student1@student.monash.edu", "Student123!")

    def login_student2(self):
        """Return the second seeded student account."""
        return self.context.auth_controller.login("student2@student.monash.edu", "Student123!")

    def login_admin(self):
        """Return the seeded admin account."""
        return self.context.auth_controller.login("admin@monash.edu", "Admin1234!")
