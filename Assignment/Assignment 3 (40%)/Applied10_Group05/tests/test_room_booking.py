"""Protect MSSRB room catalogue, availability, and booking-window rules."""

from datetime import date, time
from decimal import Decimal
from io import StringIO
from unittest.mock import patch

from test_utils import MSSRBTestCase

from mssrb.boundary.admin_menu import AdminMenu
from mssrb.boundary.menu_renderer import (
    MenuRenderer,
    format_opening_hours,
    parse_optional_date,
    parse_optional_positive_int,
    parse_optional_room_type,
    parse_required_time,
)
from mssrb.boundary.student_menu import StudentMenu
from mssrb.entity.enums import RoomType
from mssrb.entity.opening_hours import OpeningHours
from mssrb.entity.time_slot import TimeSlot
from mssrb.repository.account_repository import AccountRepository
from mssrb.util.exceptions import ConflictError, InsufficientFundsError, UnsupportedFeatureError, ValidationError


class RoomBookingTests(MSSRBTestCase):
    """Verify room pricing, search, availability, checkout, and booking limits."""

    def test_room_type_pricing_and_search(self):
        """Ensure room prices are fixed by type and capacity search filters correctly."""
        rooms = self.context.room_controller.list_rooms()
        prices = {room.room_type: room.hourly_rate for room in rooms}
        self.assertEqual(prices[RoomType.SMALL], Decimal("10.00"))
        self.assertEqual(prices[RoomType.MEDIUM], Decimal("40.00"))
        self.assertEqual(prices[RoomType.LARGE], Decimal("80.00"))
        results = self.context.room_controller.search_rooms(capacity=5)
        self.assertEqual({room.room_type for room in results}, {RoomType.MEDIUM, RoomType.LARGE})
        self.assertEqual(self.context.room_controller.search_rooms(capacity=99), [])

    def test_room_opening_hours_are_formatted_for_terminal_lists(self):
        """Ensure admin and student room lists show readable opening hours."""
        room = self.context.room_controller.list_rooms()[0]
        _, opening_hours = self.context.room_controller.room_details(room.room_id)
        self.assertEqual(format_opening_hours(opening_hours), "Daily 08:00-22:00")

        admin_menu = AdminMenu(self.context, MenuRenderer())
        self.assertIn("hours: Daily 08:00-22:00", admin_menu._room_summary(room))

        student_menu = StudentMenu(self.context, MenuRenderer())
        self.assertEqual(student_menu._opening_hours_label(room.room_id), "Daily 08:00-22:00")

    def test_room_filter_parse_errors_are_clear(self):
        """Ensure terminal room-search parsing reports clear validation errors."""
        with self.assertRaisesRegex(ValidationError, "Room type must be SMALL"):
            parse_optional_room_type("tiny")
        with self.assertRaisesRegex(ValidationError, "Minimum capacity must be a whole number"):
            parse_optional_positive_int("two", "Minimum capacity")
        self.assertEqual(parse_optional_date("2026-05-02"), date(2026, 5, 2))
        self.assertEqual(parse_optional_date("02/05/2026"), date(2026, 5, 2))
        with self.assertRaisesRegex(ValidationError, "Date must use YYYY-MM-DD or DD/MM/YYYY"):
            parse_optional_date("32/05/2026")
        with self.assertRaisesRegex(ValidationError, "Start time must use HH:MM"):
            parse_required_time("10am")

    def test_renderer_prompt_value_retries_invalid_input(self):
        """Ensure field-level prompt helpers retry invalid input before returning."""
        renderer = MenuRenderer()
        with patch("builtins.input", side_effect=["10am", "10:30"]), patch("sys.stdout", new=StringIO()):
            parsed = renderer.prompt_value("Start time", parse_required_time)
        self.assertEqual(parsed, time(10, 30))

    def test_renderer_prompt_value_returns_none_on_back(self):
        """Ensure field-level prompt helpers support local back commands."""
        renderer = MenuRenderer()
        with patch("builtins.input", side_effect=["back"]):
            self.assertIsNone(renderer.prompt_value("Start time", parse_required_time))

    def test_admin_cannot_update_price_or_manage_equipment_quantity(self):
        """Ensure unsupported admin price and equipment-stock controls remain blocked."""
        with self.assertRaises(UnsupportedFeatureError):
            self.context.admin_controller.admin_service.update_room_price("ROOM-SMALL-1", Decimal("1.00"))
        with self.assertRaises(UnsupportedFeatureError):
            self.context.admin_controller.admin_service.manage_equipment_quantity("ROOM-SMALL-1", 10)

    def test_opening_hours_validation(self):
        """Ensure opening hours must close after they open."""
        with self.assertRaisesRegex(ValidationError, "same day"):
            self.context.admin_controller.update_opening_hours(
                "ROOM-SMALL-1",
                [OpeningHours("ROOM-SMALL-1", weekday, time(22, 0), time(8, 0)) for weekday in range(7)],
            )

    def test_booking_date_window_is_checked_before_time_input(self):
        """Ensure impossible booking dates are rejected before asking for time/duration."""
        menu = StudentMenu(self.context, MenuRenderer())
        with self.assertRaisesRegex(ValidationError, "future"):
            menu._validate_booking_date_only(date(2026, 4, 30))
        with self.assertRaisesRegex(ValidationError, "3 weeks"):
            menu._validate_booking_date_only(date(2026, 7, 7))
        menu._validate_booking_date_only(date(2026, 5, 22))

    def test_booking_duration_and_window_rules(self):
        """Ensure duration increments, minimum duration, and three-week window are enforced."""
        student = self.login_student1()
        with self.assertRaises(ValidationError):
            self.context.booking_controller.prepare_checkout(
                student.account_id,
                "ROOM-SMALL-1",
                TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("0.5")),
                False,
                "",
                False,
            )
        with self.assertRaises(ValidationError):
            self.context.booking_controller.prepare_checkout(
                student.account_id,
                "ROOM-SMALL-1",
                TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.2")),
                False,
                "",
                False,
            )
        with self.assertRaises(ValidationError):
            self.context.booking_controller.prepare_checkout(
                student.account_id,
                "ROOM-LARGE-1",
                TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.5")),
                False,
                "",
                False,
            )
        with self.assertRaises(ValidationError):
            self.context.booking_controller.prepare_checkout(
                student.account_id,
                "ROOM-SMALL-1",
                TimeSlot(date(2026, 5, 23), time(10, 0), Decimal("1.0")),
                False,
                "",
                False,
            )

    def test_medium_and_large_advance_rules(self):
        """Ensure medium and large rooms enforce their advance-booking thresholds."""
        student = self.login_student1()
        with self.assertRaises(ValidationError):
            self.context.booking_controller.prepare_checkout(
                student.account_id,
                "ROOM-MEDIUM-1",
                TimeSlot(date(2026, 5, 1), time(11, 0), Decimal("2.0")),
                False,
                "",
                False,
            )
        with self.assertRaises(ValidationError):
            self.context.booking_controller.prepare_checkout(
                student.account_id,
                "ROOM-LARGE-1",
                TimeSlot(date(2026, 5, 2), time(8, 0), Decimal("2.0")),
                False,
                "",
                False,
            )

    def test_calculated_availability_room_conflict_student_overlap_and_duplicate(self):
        """Ensure availability is calculated from bookings and rejects conflicts."""
        student1 = self.login_student1()
        student2 = self.login_student2()
        slot = TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0"))
        self.context.booking_controller.confirm_booking(student1.account_id, "ROOM-SMALL-1", slot, False, "", False)
        available_rooms = self.context.room_controller.search_rooms(
            booking_date=slot.date,
            start_time=slot.start_time,
            duration_hours=slot.duration_hours,
            student_account_id=student2.account_id,
        )
        self.assertNotIn("ROOM-SMALL-1", [room.room_id for room in available_rooms])
        with self.assertRaises(ConflictError):
            self.context.booking_controller.prepare_checkout(
                student2.account_id,
                "ROOM-SMALL-1",
                slot,
                False,
                "",
                False,
            )
        with self.assertRaises(ConflictError):
            self.context.booking_controller.prepare_checkout(
                student1.account_id,
                "ROOM-SMALL-1",
                slot,
                False,
                "",
                False,
            )
        overlap_slot = TimeSlot(date(2026, 5, 2), time(10, 30), Decimal("2.0"))
        with self.assertRaises(ConflictError):
            self.context.booking_controller.prepare_checkout(
                student1.account_id,
                "ROOM-MEDIUM-1",
                overlap_slot,
                False,
                "",
                False,
            )

    def test_insufficient_funds_and_no_deduction_before_final_confirmation(self):
        """Ensure failed checkout preparation does not create bookings or deduct funds."""
        student = self.login_student1()
        repo = AccountRepository(self.data_dir)
        student.balance = Decimal("5.00")
        repo.save_account(student)
        slot = TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0"))
        with self.assertRaises(InsufficientFundsError):
            self.context.booking_controller.prepare_checkout(student.account_id, "ROOM-SMALL-1", slot, False, "", False)
        self.assertEqual(len(self.context.booking_controller.list_student_bookings(student.account_id)), 0)
        self.assertEqual(
            AccountRepository(self.data_dir).find_by_id(student.account_id).balance,
            Decimal("5.00"),
        )

    def test_prepare_checkout_does_not_create_booking_or_deduct(self):
        """Ensure checkout review is side-effect free until confirmation."""
        student = self.login_student1()
        slot = TimeSlot(date(2026, 5, 2), time(11, 0), Decimal("1.0"))
        quote = self.context.booking_controller.prepare_checkout(
            student.account_id,
            "ROOM-SMALL-1",
            slot,
            False,
            "",
            False,
        )
        self.assertEqual(quote.total_due, Decimal("10.00"))
        self.assertEqual(len(self.context.booking_controller.list_student_bookings(student.account_id)), 0)
        self.assertEqual(self.context.student_controller.profile(student.account_id).balance, Decimal("1000.00"))

    def test_final_availability_recheck_prevents_race_booking(self):
        """Ensure confirmation repeats availability validation before mutation."""
        student1 = self.login_student1()
        student2 = self.login_student2()
        slot = TimeSlot(date(2026, 5, 2), time(12, 0), Decimal("1.0"))
        self.context.booking_controller.prepare_checkout(student1.account_id, "ROOM-SMALL-1", slot, False, "", False)
        self.context.booking_controller.confirm_booking(student2.account_id, "ROOM-SMALL-1", slot, False, "", False)
        with self.assertRaises(ConflictError):
            self.context.booking_controller.confirm_booking(student1.account_id, "ROOM-SMALL-1", slot, False, "", False)
        self.assertEqual(self.context.student_controller.profile(student1.account_id).balance, Decimal("1000.00"))

    def test_active_future_booking_limit(self):
        """Ensure students can hold fewer than three active future bookings."""
        student = self.login_student1()
        for index, hour in enumerate([10, 12, 14], start=1):
            self.context.booking_controller.confirm_booking(
                student.account_id,
                "ROOM-SMALL-1",
                TimeSlot(date(2026, 5, index + 1), time(hour, 0), Decimal("1.0")),
                False,
                "",
                False,
            )
        with self.assertRaises(ValidationError):
            self.context.booking_controller.prepare_checkout(
                student.account_id,
                "ROOM-MEDIUM-1",
                TimeSlot(date(2026, 5, 5), time(10, 0), Decimal("2.0")),
                False,
                "",
                False,
            )
