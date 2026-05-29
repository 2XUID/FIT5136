"""Protect MSSRB cancellation, strike, ban, no-show, and admin status rules."""

from datetime import date, datetime, time
from decimal import Decimal
from io import StringIO
from unittest.mock import patch

from test_utils import MSSRBTestCase

from mssrb.boundary.admin_menu import AdminMenu
from mssrb.boundary.menu_renderer import MenuRenderer
from mssrb.boundary.student_menu import StudentMenu
from mssrb.entity.enums import BanStatus, BookingStatus, DepositStatus, StrikeType, TransactionType
from mssrb.entity.time_slot import TimeSlot
from mssrb.repository.booking_repository import BookingRepository
from mssrb.repository.deposit_repository import DepositRepository
from mssrb.util.exceptions import ConflictError, NotFoundError, ValidationError


class CancellationAdminTests(MSSRBTestCase):
    """Verify cancellation refunds, conduct outcomes, room deletion, and admin actions."""

    def test_on_time_cancellation_full_refund_and_no_strike(self):
        """Ensure on-time cancellation gives full refund and no strike."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        result = self.context.booking_controller.cancel_booking(student.account_id, booking.booking_id)
        self.assertFalse(result["is_late"])
        self.assertEqual(result["cash_refund"], Decimal("10.00"))
        self.assertIsNone(result["strike"])
        self.assertIsNone(result["ban"])
        self.assertEqual(self.context.student_controller.profile(student.account_id).balance, Decimal("1000.00"))

    def test_cancellation_preview_does_not_mutate_booking_balance_or_deposit(self):
        """Ensure cancellation review can be shown before cancellation is confirmed."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            True,
        )
        preview = self.context.booking_controller.preview_cancellation(student.account_id, booking.booking_id)
        self.assertEqual(preview["cash_refund"], Decimal("10.00"))
        self.assertEqual(preview["deposit_refund"], Decimal("100.00"))
        updated = self.context.booking_controller.list_student_bookings(student.account_id)[0]
        self.assertEqual(updated.status, BookingStatus.CONFIRMED)
        deposit = DepositRepository(self.data_dir).find_by_id(booking.deposit_id)
        self.assertEqual(deposit.status, DepositStatus.HELD)
        self.assertEqual(self.context.student_controller.profile(student.account_id).balance, Decimal("890.00"))

    def test_late_cancellation_refund_strike_and_deposit_refund(self):
        """Ensure late cancellation applies partial refund, strike, and deposit refund."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 1), time(9, 20), Decimal("1.0")),
            False,
            "",
            True,
        )
        result = self.context.booking_controller.cancel_booking(student.account_id, booking.booking_id)
        self.assertTrue(result["is_late"])
        self.assertEqual(result["cash_refund"], Decimal("5.00"))
        self.assertEqual(result["deposit_refund"], Decimal("100.00"))
        self.assertIsNotNone(result["strike"])
        cancelled = self.context.booking_controller.list_student_bookings(student.account_id)[0]
        self.assertEqual(cancelled.status, BookingStatus.CANCELLED)

    def test_large_room_cancellation_more_than_four_hours_before_start_is_on_time(self):
        """Ensure large-room cancellation is not late before the 4-hour threshold."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-LARGE-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("2.0")),
            False,
            "",
            False,
        )
        self.clock.set_now(datetime(2026, 5, 2, 5, 30, 0))
        preview = self.context.booking_controller.preview_cancellation(student.account_id, booking.booking_id)
        result = self.context.booking_controller.cancel_booking(student.account_id, booking.booking_id)
        self.assertFalse(preview["is_late"])
        self.assertFalse(result["is_late"])
        self.assertEqual(result["cash_refund"], Decimal("160.00"))
        self.assertIsNone(result["strike"])
        self.assertEqual(self.context.student_controller.profile(student.account_id).balance, Decimal("1000.00"))

    def test_large_room_late_cancellation_within_four_hours_refunds_30_percent(self):
        """Ensure confirmed large-room late cancellation gives only a 30 percent refund."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-LARGE-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("2.0")),
            False,
            "",
            False,
        )
        self.clock.set_now(datetime(2026, 5, 2, 6, 30, 0))
        preview = self.context.booking_controller.preview_cancellation(student.account_id, booking.booking_id)
        result = self.context.booking_controller.cancel_booking(student.account_id, booking.booking_id)
        self.assertTrue(preview["is_late"])
        self.assertTrue(result["is_late"])
        self.assertEqual(preview["cash_refund"], Decimal("48.00"))
        self.assertEqual(result["cash_refund"], Decimal("48.00"))
        self.assertIsNotNone(result["strike"])
        self.assertEqual(self.context.student_controller.profile(student.account_id).balance, Decimal("888.00"))

    def test_three_late_cancellation_strikes_trigger_ban(self):
        """Ensure three late-cancellation strikes trigger a booking ban."""
        student = self.login_student1()
        ban = None
        for _ in range(3):
            booking = self.context.booking_controller.confirm_booking(
                student.account_id,
                "ROOM-SMALL-1",
                TimeSlot(date(2026, 5, 1), time(9, 25), Decimal("1.0")),
                False,
                "",
                False,
            )
            result = self.context.booking_controller.cancel_booking(student.account_id, booking.booking_id)
            ban = result["ban"] or ban
        self.assertIsNotNone(ban)
        with self.assertRaises(ValidationError):
            self.context.booking_controller.prepare_checkout(
                student.account_id,
                "ROOM-SMALL-1",
                TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
                False,
                "",
                False,
            )

    def test_room_deletion_blocked_by_active_future_booking(self):
        """Ensure active/future bookings block room deletion."""
        student = self.login_student1()
        self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        with self.assertRaises(ConflictError):
            self.context.admin_controller.delete_room("ROOM-SMALL-1")

    def test_room_deletion_allows_past_confirmed_booking(self):
        """Ensure past confirmed bookings remain history but do not block deletion."""
        student = self.login_student1()
        self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        self.clock.set_now(datetime(2026, 5, 2, 11, 30, 0))
        self.context.admin_controller.delete_room("ROOM-SMALL-1")
        with self.assertRaises(NotFoundError):
            self.context.room_controller.room_details("ROOM-SMALL-1")

    def test_admin_check_in_and_check_out_refunds_deposit(self):
        """Ensure check-out refunds equipment deposit when equipment is returned."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            True,
        )
        self.clock.set_now(datetime(2026, 5, 2, 10, 5, 0))
        self.context.admin_controller.check_in(booking.booking_id)
        self.context.admin_controller.check_out(booking.booking_id, True, Decimal("0.00"), "")
        updated = BookingRepository(self.data_dir).find_by_id(booking.booking_id)
        self.assertEqual(updated.status, BookingStatus.CHECKED_OUT)
        deposit = DepositRepository(self.data_dir).find_by_id(booking.deposit_id)
        self.assertEqual(deposit.status, DepositStatus.REFUNDED)
        self.assertEqual(self.context.student_controller.profile(student.account_id).balance, Decimal("990.00"))

    def test_admin_booking_selection_orders_nearest_time_first(self):
        """Ensure admin booking lists are ordered nearest to the current time."""
        student = self.login_student1()
        near = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 1), time(9, 30), Decimal("1.0")),
            False,
            "",
            False,
        )
        middle = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 1), time(12, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        far = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 3), time(10, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        menu = AdminMenu(self.context, MenuRenderer())
        ordered = menu._sorted_bookings([far, middle, near], {BookingStatus.CONFIRMED})
        self.assertEqual(
            [booking.booking_id for booking in ordered],
            [near.booking_id, middle.booking_id, far.booking_id],
        )

    def test_admin_check_in_decline_does_not_mutate_booking(self):
        """Ensure admin status actions do not mutate records before confirmation."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 1), time(9, 30), Decimal("1.0")),
            False,
            "",
            False,
        )
        menu = AdminMenu(self.context, MenuRenderer())
        with patch("builtins.input", side_effect=["1", "n"]), patch("sys.stdout", new=StringIO()):
            menu._check_in()
        updated = BookingRepository(self.data_dir).find_by_id(booking.booking_id)
        self.assertEqual(updated.status, BookingStatus.CONFIRMED)

    def test_admin_menu_parsers_reject_late_invalid_fields(self):
        """Ensure admin create/update prompts can catch common invalid values locally."""
        self.assertEqual(AdminMenu._parse_time("08:30"), time(8, 30))
        with self.assertRaisesRegex(ValidationError, "HH:MM"):
            AdminMenu._parse_time("8")
        with self.assertRaisesRegex(ValidationError, "Damage amount cannot be negative"):
            AdminMenu._parse_non_negative_money("-1")

    def test_admin_create_room_guide_explains_expected_fields(self):
        """Ensure create-room guidance gives concrete examples before prompting."""
        guide = "\n".join(AdminMenu._create_room_example_lines())
        self.assertIn("Room name: LTB-G12 Focus Room", guide)
        self.assertIn("SMALL: capacity 1-2, AUD 10.00/hr", guide)
        self.assertIn("MEDIUM: capacity 3-6, AUD 40.00/hr", guide)
        self.assertIn("LARGE: capacity 5-10, AUD 80.00/hr", guide)
        self.assertIn("price and default equipment", guide)

    def test_admin_create_room_requires_name_building_and_location(self):
        """Ensure required create-room text fields retry instead of accepting blanks."""
        menu = AdminMenu(self.context, MenuRenderer())
        inputs = [
            "",
            "North Wing Focus Room",
            "",
            "Learning and Teaching Building",
            "",
            "Clayton Campus, Level 1",
            "small",
            "2",
            "",
            "08:00",
            "22:00",
        ]
        with patch("builtins.input", side_effect=inputs), patch("sys.stdout", new=StringIO()) as output:
            values = menu._collect_room_details()

        self.assertEqual(values["room_name"], "North Wing Focus Room")
        self.assertEqual(values["building"], "Learning and Teaching Building")
        self.assertEqual(values["location"], "Clayton Campus, Level 1")
        self.assertIn("Error: Room name is required.", output.getvalue())
        self.assertIn("Error: Building is required.", output.getvalue())
        self.assertIn("Error: Location is required.", output.getvalue())

    def test_demo_seed_has_checked_in_booking_for_admin_checkout(self):
        """Ensure default demo data lets admins open the check-out flow immediately."""
        self.context.seed_service.reset_data(include_demo_activity=True)
        bookings = self.context.admin_controller.list_bookings()
        checked_in = [booking for booking in bookings if booking.status == BookingStatus.CHECKED_IN]
        self.assertEqual(len(checked_in), 1)
        self.assertEqual(checked_in[0].booking_id, "BOOKING-DEMO-CHECKOUT")

    def test_demo_seed_has_hd_manual_demo_accounts_and_records(self):
        """Ensure reset demo data contains the manual-demo scenario records."""
        self.context.seed_service.reset_data(include_demo_activity=True)
        for email in (
            "student1@student.monash.edu",
            "student2@student.monash.edu",
            "student3@student.monash.edu",
            "student4@student.monash.edu",
            "admin@monash.edu",
        ):
            self.context.auth_controller.login(email, "Admin1234!" if email == "admin@monash.edu" else "Student123!")

        bookings = {booking.booking_id: booking for booking in self.context.admin_controller.list_bookings()}
        expected_booking_ids = {
            "BOOKING-DEMO-PACKAGE-HISTORY",
            "BOOKING-DEMO-CHECKOUT",
            "BOOKING-DEMO-NOSHOW-SMALL",
            "BOOKING-DEMO-NOSHOW-MEDIUM",
            "BOOKING-DEMO-NOSHOW-LARGE",
            "BOOKING-DEMO-CANCEL-DECLINE",
            "BOOKING-DEMO-CANCEL-ONTIME",
            "BOOKING-DEMO-BAN-TRIGGER",
        }
        self.assertTrue(expected_booking_ids.issubset(bookings))
        self.assertEqual(bookings["BOOKING-DEMO-CHECKOUT"].status, BookingStatus.CHECKED_IN)
        self.assertEqual(bookings["BOOKING-DEMO-NOSHOW-SMALL"].status, BookingStatus.CONFIRMED)
        self.assertGreater(bookings["BOOKING-DEMO-BAN-TRIGGER"].time_slot.start_datetime, self.clock.now())

        student2_bans = self.context.student_controller.bans("student-002")
        self.assertEqual(student2_bans[0].status, BanStatus.ACTIVE)
        self.assertEqual(len(self.context.student_controller.strikes("student-002")), 3)
        self.assertEqual(len(self.context.student_controller.strikes("student-004")), 2)
        self.assertEqual(self.context.student_controller.bans("student-004"), [])

        deposit_ids = {
            deposit.deposit_id
            for deposit in DepositRepository(self.data_dir).list_deposits()
        }
        self.assertTrue(
            {
                "DEP-DEMO-CHECKOUT",
                "DEP-DEMO-NOSHOW-SMALL",
                "DEP-DEMO-CANCEL-DECLINE",
                "DEP-DEMO-CANCEL-ONTIME",
            }.issubset(deposit_ids)
        )

    def test_student_cancellation_decline_does_not_mutate_seeded_booking(self):
        """Ensure cancellation reversal before confirmation leaves demo records unchanged."""
        self.context.seed_service.reset_data(include_demo_activity=True)
        student = self.context.auth_controller.login("student4@student.monash.edu", "Student123!")
        booking_id = "BOOKING-DEMO-CANCEL-DECLINE"
        booking_before = BookingRepository(self.data_dir).find_by_id(booking_id)
        deposit_before = DepositRepository(self.data_dir).find_by_id(booking_before.deposit_id)
        balance_before = self.context.student_controller.profile(student.account_id).balance

        menu = StudentMenu(self.context, MenuRenderer())
        with patch("builtins.input", side_effect=["1", "n"]), patch("sys.stdout", new=StringIO()):
            menu._cancel_booking(student)

        booking_after = BookingRepository(self.data_dir).find_by_id(booking_id)
        deposit_after = DepositRepository(self.data_dir).find_by_id(booking_before.deposit_id)
        self.assertEqual(booking_after.status, BookingStatus.CONFIRMED)
        self.assertEqual(deposit_after.status, deposit_before.status)
        self.assertEqual(self.context.student_controller.profile(student.account_id).balance, balance_before)

    def test_admin_check_out_decline_does_not_mutate_seeded_booking(self):
        """Ensure seeded check-out demo can show pre-confirmation reversal."""
        self.context.seed_service.reset_data(include_demo_activity=True)
        booking_id = "BOOKING-DEMO-CHECKOUT"
        booking_before = BookingRepository(self.data_dir).find_by_id(booking_id)
        deposit_before = DepositRepository(self.data_dir).find_by_id(booking_before.deposit_id)

        menu = AdminMenu(self.context, MenuRenderer())
        with patch("builtins.input", side_effect=["1", "y", "n"]), patch("sys.stdout", new=StringIO()):
            menu._check_out()

        booking_after = BookingRepository(self.data_dir).find_by_id(booking_id)
        deposit_after = DepositRepository(self.data_dir).find_by_id(booking_before.deposit_id)
        self.assertEqual(booking_after.status, BookingStatus.CHECKED_IN)
        self.assertEqual(deposit_after.status, deposit_before.status)

    def test_admin_no_show_decline_does_not_mutate_seeded_booking(self):
        """Ensure seeded no-show demo can show pre-confirmation reversal."""
        self.context.seed_service.reset_data(include_demo_activity=True)
        booking_id = "BOOKING-DEMO-NOSHOW-SMALL"
        booking_before = BookingRepository(self.data_dir).find_by_id(booking_id)
        deposit_before = DepositRepository(self.data_dir).find_by_id(booking_before.deposit_id)

        menu = AdminMenu(self.context, MenuRenderer())
        choices = menu._sorted_bookings(
            self.context.admin_controller.list_bookings(),
            {BookingStatus.CONFIRMED},
        )
        choice = str([booking.booking_id for booking in choices].index(booking_id) + 1)
        with patch("builtins.input", side_effect=[choice, "n"]), patch("sys.stdout", new=StringIO()):
            menu._mark_no_show()

        booking_after = BookingRepository(self.data_dir).find_by_id(booking_id)
        deposit_after = DepositRepository(self.data_dir).find_by_id(booking_before.deposit_id)
        self.assertEqual(booking_after.status, BookingStatus.CONFIRMED)
        self.assertEqual(deposit_after.status, deposit_before.status)

    def test_seeded_on_time_cancellation_frees_slot_and_refunds_deposit(self):
        """Ensure cancelling a seeded on-time booking updates status and availability."""
        self.context.seed_service.reset_data(include_demo_activity=True)
        student4 = self.context.auth_controller.login("student4@student.monash.edu", "Student123!")
        booking = BookingRepository(self.data_dir).find_by_id("BOOKING-DEMO-CANCEL-ONTIME")
        result = self.context.booking_controller.cancel_booking(student4.account_id, booking.booking_id)
        self.assertFalse(result["is_late"])
        self.assertEqual(result["cash_refund"], Decimal("10.00"))
        self.assertEqual(result["deposit_refund"], Decimal("100.00"))
        updated = BookingRepository(self.data_dir).find_by_id(booking.booking_id)
        self.assertEqual(updated.status, BookingStatus.CANCELLED)

        student1 = self.context.auth_controller.login("student1@student.monash.edu", "Student123!")
        quote = self.context.booking_controller.prepare_checkout(
            student1.account_id,
            booking.room_id,
            booking.time_slot,
            False,
            "",
            False,
        )
        self.assertEqual(quote.total_due, Decimal("10.00"))

    def test_seeded_third_late_cancellation_triggers_ban(self):
        """Ensure the seeded two-strike student can trigger ban activation live."""
        self.context.seed_service.reset_data(include_demo_activity=True)
        student4 = self.context.auth_controller.login("student4@student.monash.edu", "Student123!")
        result = self.context.booking_controller.cancel_booking(student4.account_id, "BOOKING-DEMO-BAN-TRIGGER")
        self.assertTrue(result["is_late"])
        self.assertIsNotNone(result["strike"])
        self.assertIsNotNone(result["ban"])
        self.assertEqual(result["ban"].status, BanStatus.ACTIVE)
        self.assertEqual(len(self.context.student_controller.strikes(student4.account_id)), 3)
        with self.assertRaisesRegex(ValidationError, "banned"):
            self.context.booking_controller.prepare_checkout(
                student4.account_id,
                "ROOM-SMALL-1",
                TimeSlot(date(2026, 5, 2), time(14, 0), Decimal("1.0")),
                False,
                "",
                False,
            )

    def test_seeded_small_no_show_restores_package_deposit_and_records_strike(self):
        """Ensure seeded small no-show restores package/deposit and records one strike."""
        self.context.seed_service.reset_data(include_demo_activity=True)
        before_strikes = len(self.context.student_controller.strikes("student-003"))
        result = self.context.admin_controller.mark_no_show("BOOKING-DEMO-NOSHOW-SMALL")
        self.assertEqual(result["cash_refund"], Decimal("0.00"))
        self.assertEqual(result["package_hours_restored"], Decimal("0.2"))
        self.assertEqual(result["deposit_refund"], Decimal("100.00"))
        booking = BookingRepository(self.data_dir).find_by_id("BOOKING-DEMO-NOSHOW-SMALL")
        self.assertEqual(booking.status, BookingStatus.NO_SHOW)
        deposit = DepositRepository(self.data_dir).find_by_id("DEP-DEMO-NOSHOW-SMALL")
        self.assertEqual(deposit.status, DepositStatus.REFUNDED)
        package = self.context.funds_controller.list_packages("student-003")[0]
        self.assertEqual(package.hours_remaining, Decimal("11.2"))
        self.assertEqual(result["strike"].strike_type, StrikeType.NO_SHOW)
        self.assertIsNone(result["ban"])
        self.assertEqual(len(self.context.student_controller.strikes("student-003")), before_strikes + 1)
        transaction_types = {
            transaction.transaction_type
            for transaction in self.context.student_controller.transactions("student-003")
        }
        self.assertIn(TransactionType.PACKAGE_HOURS_RESTORED, transaction_types)
        self.assertIn(TransactionType.EQUIPMENT_DEPOSIT_REFUND, transaction_types)
        self.assertIn(TransactionType.NO_SHOW_FORFEITURE, transaction_types)

    def test_seeded_medium_and_large_no_show_forfeit_full_payment(self):
        """Ensure seeded medium and large no-show scenarios retain full room payment."""
        self.context.seed_service.reset_data(include_demo_activity=True)
        medium = self.context.admin_controller.mark_no_show("BOOKING-DEMO-NOSHOW-MEDIUM")
        large = self.context.admin_controller.mark_no_show("BOOKING-DEMO-NOSHOW-LARGE")
        self.assertEqual(medium["cash_refund"], Decimal("0.00"))
        self.assertEqual(large["cash_refund"], Decimal("0.00"))
        bookings = {
            booking.booking_id: booking
            for booking in self.context.admin_controller.list_bookings()
        }
        self.assertEqual(bookings["BOOKING-DEMO-NOSHOW-MEDIUM"].status, BookingStatus.NO_SHOW)
        self.assertEqual(bookings["BOOKING-DEMO-NOSHOW-LARGE"].status, BookingStatus.NO_SHOW)
        strikes = self.context.student_controller.strikes("student-003")
        self.assertEqual([strike.strike_type for strike in strikes], [StrikeType.NO_SHOW, StrikeType.NO_SHOW])

    def test_admin_check_out_damage_partially_retains_deposit(self):
        """Ensure deposit damage handling can retain part of the held amount."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(12, 0), Decimal("1.0")),
            False,
            "",
            True,
        )
        self.clock.set_now(datetime(2026, 5, 2, 12, 5, 0))
        self.context.admin_controller.check_in(booking.booking_id)
        self.context.admin_controller.check_out(booking.booking_id, False, Decimal("40.00"), "Damaged monitor cable")
        deposit = DepositRepository(self.data_dir).find_by_id(booking.deposit_id)
        self.assertEqual(deposit.status, DepositStatus.PARTIALLY_DEDUCTED)
        self.assertEqual(deposit.damage_deducted, Decimal("40.00"))
        self.assertEqual(self.context.student_controller.profile(student.account_id).balance, Decimal("950.00"))

    def test_admin_cannot_check_in_before_start_or_final_15_minutes(self):
        """Ensure check-in timing is limited to the allowed booking window."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        with self.assertRaises(ValidationError):
            self.context.admin_controller.check_in(booking.booking_id)
        self.clock.set_now(datetime(2026, 5, 2, 10, 45, 0))
        with self.assertRaises(ValidationError):
            self.context.admin_controller.check_in(booking.booking_id)

    def test_small_room_no_show_forfeits_80_percent_and_refunds_deposit(self):
        """Ensure small-room no-show forfeits 80 percent and refunds deposit."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            True,
        )
        self.clock.set_now(datetime(2026, 5, 2, 10, 45, 0))
        result = self.context.admin_controller.mark_no_show(booking.booking_id)
        self.assertEqual(result["cash_refund"], Decimal("2.00"))
        self.assertEqual(result["deposit_refund"], Decimal("100.00"))
        self.assertEqual(result["strike"].strike_type, StrikeType.NO_SHOW)
        updated = BookingRepository(self.data_dir).find_by_id(booking.booking_id)
        self.assertEqual(updated.status, BookingStatus.NO_SHOW)
        deposit = DepositRepository(self.data_dir).find_by_id(booking.deposit_id)
        self.assertEqual(deposit.status, DepositStatus.REFUNDED)
        self.assertEqual(self.context.student_controller.profile(student.account_id).balance, Decimal("992.00"))

    def test_medium_room_no_show_forfeits_full_room_payment(self):
        """Ensure medium-room no-show retains the full room payment."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-MEDIUM-1",
            TimeSlot(date(2026, 5, 2), time(13, 0), Decimal("2.0")),
            False,
            "",
            False,
        )
        self.clock.set_now(datetime(2026, 5, 2, 14, 45, 0))
        result = self.context.admin_controller.mark_no_show(booking.booking_id)
        self.assertEqual(result["cash_refund"], Decimal("0.00"))
        self.assertEqual(result["strike"].strike_type, StrikeType.NO_SHOW)
        self.assertEqual(self.context.student_controller.profile(student.account_id).balance, Decimal("920.00"))

    def test_large_room_no_show_forfeits_full_room_payment(self):
        """Ensure large-room no-show forfeits the full room payment."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-LARGE-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("2.0")),
            False,
            "",
            False,
        )
        self.clock.set_now(datetime(2026, 5, 2, 11, 45, 0))
        result = self.context.admin_controller.mark_no_show(booking.booking_id)
        self.assertEqual(result["cash_refund"], Decimal("0.00"))
        self.assertEqual(result["strike"].strike_type, StrikeType.NO_SHOW)
        self.assertEqual(self.context.student_controller.profile(student.account_id).balance, Decimal("840.00"))

    def test_no_show_strikes_contribute_to_three_strike_ban(self):
        """Ensure no-show strikes share the same three-strike ban threshold."""
        student = self.login_student1()
        bookings = [
            self.context.booking_controller.confirm_booking(
                student.account_id,
                "ROOM-SMALL-1",
                TimeSlot(date(2026, 5, 2), start, Decimal("1.0")),
                False,
                "",
                False,
            )
            for start in (time(10, 0), time(12, 0), time(14, 0))
        ]

        ban = None
        for booking in bookings:
            self.clock.set_now(booking.time_slot.end_datetime)
            result = self.context.admin_controller.mark_no_show(booking.booking_id)
            ban = result["ban"] or ban

        self.assertIsNotNone(ban)
        self.assertEqual(ban.status, BanStatus.ACTIVE)
        self.assertEqual(len(self.context.student_controller.strikes(student.account_id)), 3)
        with self.assertRaisesRegex(ValidationError, "banned"):
            self.context.booking_controller.prepare_checkout(
                student.account_id,
                "ROOM-SMALL-1",
                TimeSlot(date(2026, 5, 3), time(10, 0), Decimal("1.0")),
                False,
                "",
                False,
            )

    def test_admin_confirm_show_reverts_no_show_strike_and_ban(self):
        """Ensure correcting a no-show removes its strike and any ban it caused."""
        student = self.login_student1()
        conduct = self.context.booking_controller.booking_service.conduct_service
        conduct.record_late_cancellation(student.account_id, "LATE-1", self.clock.now())
        conduct.record_late_cancellation(student.account_id, "LATE-2", self.clock.now())
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        self.clock.set_now(datetime(2026, 5, 2, 10, 45, 0))
        no_show = self.context.admin_controller.mark_no_show(booking.booking_id)
        self.assertIsNotNone(no_show["ban"])

        result = self.context.admin_controller.confirm_show(booking.booking_id)
        updated = BookingRepository(self.data_dir).find_by_id(booking.booking_id)

        self.assertEqual(updated.status, BookingStatus.CONFIRMED)
        self.assertEqual(len(result["removed_strikes"]), 1)
        self.assertEqual(result["removed_strikes"][0].strike_type, StrikeType.NO_SHOW)
        self.assertEqual(len(result["removed_bans"]), 1)
        self.assertEqual(len(self.context.student_controller.strikes(student.account_id)), 2)
        self.assertEqual(self.context.student_controller.bans(student.account_id), [])
        quote = self.context.booking_controller.prepare_checkout(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 3), time(10, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        self.assertEqual(quote.total_due, Decimal("10.00"))
