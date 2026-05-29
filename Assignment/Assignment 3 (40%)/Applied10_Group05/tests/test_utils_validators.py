"""Cover utility, validator, and small domain edge cases."""

from datetime import date, datetime, time
from decimal import Decimal
from hashlib import sha256

from test_utils import MSSRBTestCase

from mssrb.boundary.menu_renderer import (
    MenuRenderer,
    format_opening_hours,
    is_back_command,
    parse_decimal,
    parse_optional_date,
    parse_optional_positive_int,
    parse_required_date,
    parse_required_time,
)
from mssrb.entity.enums import RoomType
from mssrb.entity.equipment import EquipmentBundle
from mssrb.entity.opening_hours import OpeningHours
from mssrb.entity.time_slot import TimeSlot
from mssrb.util.constants import EQUIPMENT_DEPOSIT
from mssrb.util.csv_utils import ensure_directory, safe_csv_text
from mssrb.util.exceptions import ValidationError
from mssrb.util.money import decimal_hours, format_money, money
from mssrb.util.security import hash_password, password_needs_rehash, verify_password
from mssrb.validator.account_validator import AccountValidator
from mssrb.validator.booking_validator import BookingValidator
from mssrb.validator.room_validator import RoomValidator


class UtilityValidatorTests(MSSRBTestCase):
    """Exercise uncovered validator partitions and utility helper branches."""

    def test_equipment_bundle_and_money_helpers_express_fixed_deposit(self):
        """Ensure the equipment bundle is a fixed concept, not stock inventory."""
        bundle = EquipmentBundle()

        self.assertEqual(bundle.name, "Additional Equipment Bundle")
        self.assertEqual(bundle.description, "monitor, projector, whiteboard")
        self.assertEqual(bundle.deposit_amount, Decimal("100.00"))
        self.assertEqual(bundle.deposit_amount, EQUIPMENT_DEPOSIT)
        self.assertEqual(money("10.005"), Decimal("10.01"))
        self.assertEqual(decimal_hours("1.24"), Decimal("1.2"))
        self.assertEqual(format_money("7"), "AUD 7.00")

    def test_csv_directory_and_safe_text_helpers_cover_safe_and_formula_values(self):
        """Ensure CSV helpers create directories and neutralise formula-leading text."""
        nested = self.data_dir / "nested" / "csv"
        ensure_directory(nested)

        self.assertTrue(nested.exists())
        self.assertEqual(safe_csv_text("plain"), "plain")
        self.assertEqual(safe_csv_text("@formula"), "'@formula")

    def test_security_helpers_reject_malformed_hashes_and_old_pbkdf2_costs(self):
        """Ensure password verification handles malformed and legacy hashes safely."""
        current_hash = hash_password("Student123!")
        old_hash = current_hash.replace("$120000$", "$1$")

        self.assertTrue(verify_password("Student123!", current_hash))
        self.assertFalse(verify_password("Student123!", "pbkdf2_sha256$bad"))
        self.assertFalse(verify_password("wrong", sha256("Student123!".encode("utf-8")).hexdigest()))
        self.assertTrue(password_needs_rehash(sha256("Student123!".encode("utf-8")).hexdigest()))
        self.assertTrue(password_needs_rehash(old_hash))
        self.assertTrue(password_needs_rehash("pbkdf2_sha256$bad"))
        self.assertFalse(password_needs_rehash(current_hash))

    def test_account_validator_valid_and_invalid_partitions(self):
        """Cover blank required fields, admin email, student ID, password, and phone partitions."""
        AccountValidator.validate_admin_email("admin@monash.edu")
        AccountValidator.validate_student_id("12345678")
        AccountValidator.validate_phone("0391234567")

        with self.assertRaisesRegex(ValidationError, "Admin email"):
            AccountValidator.validate_admin_email("admin@student.monash.edu")
        with self.assertRaisesRegex(ValidationError, "Student ID"):
            AccountValidator.validate_student_id("123")
        with self.assertRaisesRegex(ValidationError, "is required"):
            AccountValidator.validate_required("   ", "Name")
        with self.assertRaisesRegex(ValidationError, "valid Australian"):
            AccountValidator.normalize_phone("12345")

    def test_booking_and_room_validator_boundary_partitions(self):
        """Cover positive-duration, past-window, capacity, and opening-time boundaries."""
        BookingValidator.validate_duration(Decimal("1.0"), RoomType.SMALL)

        with self.assertRaisesRegex(ValidationError, "positive"):
            BookingValidator.validate_duration(Decimal("0.0"), RoomType.SMALL)
        with self.assertRaisesRegex(ValidationError, "future"):
            BookingValidator.validate_booking_window(
                TimeSlot(date(2026, 5, 1), time(8, 0), Decimal("1.0")),
                RoomType.SMALL,
                datetime(2026, 5, 1, 9, 0, 0),
            )
        with self.assertRaisesRegex(ValidationError, "capacity"):
            RoomValidator.validate_capacity(RoomType.SMALL, 3)
        with self.assertRaisesRegex(ValidationError, "same day"):
            RoomValidator.validate_opening_times(time(9, 0), time(9, 0))

    def test_menu_renderer_parsers_cover_invalid_and_non_daily_formats(self):
        """Ensure parser helpers cover blank, invalid, back, and non-uniform opening-hour branches."""
        self.assertTrue(is_back_command("Back"))
        self.assertFalse(is_back_command("continue"))
        self.assertEqual(parse_decimal(" 1.25 "), Decimal("1.25"))
        self.assertIsNone(parse_optional_positive_int("", "Capacity"))
        self.assertEqual(parse_optional_positive_int("2", "Capacity"), 2)
        self.assertIsNone(parse_optional_date(""))
        self.assertEqual(parse_required_date("02/05/2026"), date(2026, 5, 2))
        self.assertEqual(parse_required_time("10:30"), time(10, 30))

        with self.assertRaisesRegex(ValueError, "valid number"):
            parse_decimal("x")
        with self.assertRaisesRegex(ValidationError, "greater than 0"):
            parse_optional_positive_int("0", "Capacity")
        with self.assertRaisesRegex(ValidationError, "Date is required"):
            parse_required_date(" ")
        with self.assertRaisesRegex(ValidationError, "HH:MM"):
            parse_required_time("10:30:45")

        hours = [
            OpeningHours("R", 1, time(9, 0), time(17, 0)),
            OpeningHours("R", 0, time(8, 0), time(12, 0)),
        ]
        self.assertEqual(format_opening_hours([]), "No opening hours recorded")
        self.assertEqual(format_opening_hours(hours), "Mon 08:00-12:00; Tue 09:00-17:00")

    def test_menu_renderer_interactive_branches(self):
        """Cover remaining renderer yes/no, option, secret, and feedback branches."""
        renderer = MenuRenderer()
        with self.patch_input([""]):
            renderer.pause()
        with self.patch_input(["maybe", "n"]):
            self.assertFalse(renderer.yes_no_or_back("Confirm"))
        with self.patch_input(["b"]):
            self.assertIsNone(renderer.yes_no_or_back("Confirm"))
        with self.patch_input(["Y"]):
            self.assertTrue(renderer.yes_no("Confirm"))
        with self.patch_input(["x", "3", "2"]):
            self.assertEqual(renderer.option(2), 2)
        with self.patch_input(["0"]):
            self.assertIsNone(renderer.option(2))
        with self.patch_getpass(["back"]):
            self.assertIsNone(renderer.secret_or_back("Password"))
        with self.patch_getpass(["back"]):
            self.assertIsNone(renderer.prompt_secret("Password", AccountValidator.validate_password))
        with self.patch_getpass(["bad", "Student123"]):
            parsed = renderer.prompt_secret("Password", AccountValidator.validate_password)
        self.assertIsNone(parsed)
        with self.patch_getpass(["ok"]):
            self.assertEqual(renderer.prompt_secret("Secret", lambda value: value.upper()), "OK")

    def patch_input(self, values):
        """Return a patch context for sequential input values."""
        from unittest.mock import patch

        return patch("builtins.input", side_effect=list(values))

    def patch_getpass(self, values):
        """Return a patch context for sequential hidden input values."""
        from unittest.mock import patch

        return patch("mssrb.boundary.menu_renderer.getpass", side_effect=list(values))
