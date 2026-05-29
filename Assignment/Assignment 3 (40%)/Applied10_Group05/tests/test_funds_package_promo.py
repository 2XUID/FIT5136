"""Protect MSSRB internal funds, package, and promo-code rules."""

from datetime import date, time
from decimal import Decimal

from test_utils import MSSRBTestCase

from mssrb.boundary.student_menu import StudentMenu
from mssrb.entity.enums import TransactionType
from mssrb.entity.time_slot import TimeSlot
from mssrb.util.exceptions import ValidationError


class FundsPackagePromoTests(MSSRBTestCase):
    """Verify internal ledger, small-room package, and NEWBIE20 behaviour."""

    def test_top_up_limits(self):
        """Ensure top-ups affect internal balance and enforce the AUD 1000 limit."""
        student = self.login_student1()
        tx = self.context.funds_controller.top_up(student.account_id, Decimal("250.00"))
        self.assertEqual(tx.balance_after, Decimal("1250.00"))
        with self.assertRaises(ValidationError):
            self.context.funds_controller.top_up(student.account_id, Decimal("0.00"))
        with self.assertRaises(ValidationError):
            self.context.funds_controller.top_up(student.account_id, Decimal("1000.01"))

    def test_funds_debit_and_credit_reject_negative_amounts(self):
        """Ensure internal ledger primitives cannot invert sign with negatives."""
        student = self.login_student1()
        with self.assertRaises(ValidationError):
            self.context.funds_controller.funds_service.debit(
                student.account_id,
                Decimal("-10.00"),
                TransactionType.BOOKING_PAYMENT,
                "TEST",
                "Negative debit",
            )
        with self.assertRaises(ValidationError):
            self.context.funds_controller.funds_service.credit(
                student.account_id,
                Decimal("-10.00"),
                TransactionType.BOOKING_REFUND,
                "TEST",
                "Negative credit",
            )
        profile = self.context.student_controller.profile(student.account_id)
        self.assertEqual(profile.balance, Decimal("1000.00"))

    def test_package_purchase_deducts_balance_and_adds_12_hours(self):
        """Ensure the fixed AUD 100 package gives 12 small-room hours."""
        student = self.login_student1()
        package = self.context.funds_controller.purchase_package(student.account_id)
        self.assertEqual(package.hours_remaining, Decimal("12.0"))
        profile = self.context.student_controller.profile(student.account_id)
        self.assertEqual(profile.balance, Decimal("900.00"))

    def test_package_usage_label_shows_package_id_for_deductions(self):
        """Ensure student history can identify which package row may be deducted."""
        student = self.login_student1()
        package = self.context.funds_controller.purchase_package(student.account_id)
        label = StudentMenu._package_usage_label(1, package)
        self.assertIn("Small-room package 1", label)
        self.assertIn(package.package_id, label)
        self.assertIn("12.0/12.0 hours remaining", label)

    def test_package_can_only_be_used_for_small_rooms(self):
        """Ensure package hours cannot subsidise medium or large room bookings."""
        student = self.login_student1()
        self.context.funds_controller.purchase_package(student.account_id)
        slot = TimeSlot(date(2026, 5, 2), time(13, 0), Decimal("2.0"))
        with self.assertRaises(ValidationError):
            self.context.booking_controller.prepare_checkout(
                student.account_id,
                "ROOM-MEDIUM-1",
                slot,
                use_package=True,
                promo_code="",
                equipment_requested=False,
            )

    def test_package_hours_apply_to_small_room(self):
        """Ensure eligible package hours reduce small-room payment and remaining hours."""
        student = self.login_student1()
        self.context.funds_controller.purchase_package(student.account_id)
        slot = TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.5"))
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            slot,
            use_package=True,
            promo_code="",
            equipment_requested=False,
        )
        self.assertEqual(booking.package_hours_applied, Decimal("1.5"))
        self.assertEqual(booking.room_payment_amount, Decimal("0.00"))
        package = self.context.funds_controller.list_packages(student.account_id)[0]
        self.assertEqual(package.hours_remaining, Decimal("10.5"))

    def test_demo_seed_records_package_purchase_and_usage(self):
        """Ensure demo seed data visibly records package purchase and package usage."""
        self.context.seed_service.reset_data(include_demo_activity=True)
        student = self.context.student_controller.profile("student-001")
        self.assertEqual(student.balance, Decimal("800.00"))
        transactions = self.context.student_controller.transactions(student.account_id)
        transaction_types = {transaction.transaction_type for transaction in transactions}
        self.assertIn(TransactionType.PACKAGE_PURCHASE, transaction_types)
        self.assertIn(TransactionType.PACKAGE_HOURS_USED, transaction_types)
        booking = self.context.booking_controller.list_student_bookings(student.account_id)[0]
        self.assertEqual(booking.booking_id, "BOOKING-DEMO-PACKAGE-HISTORY")
        self.assertEqual(booking.package_hours_applied, Decimal("11.5"))
        packages = {
            package.package_id: package
            for package in self.context.funds_controller.list_packages(student.account_id)
        }
        self.assertEqual(packages["PKG-DEMO-S1-LOW"].hours_remaining, Decimal("0.5"))
        self.assertEqual(packages["PKG-DEMO-S1-FULL"].hours_remaining, Decimal("12.0"))

    def test_demo_package_usage_consumes_across_multiple_package_records(self):
        """Ensure demo package rows support a visible multi-package consumption scenario."""
        self.context.seed_service.reset_data(include_demo_activity=True)
        student = self.context.student_controller.profile("student-001")
        quote = self.context.booking_controller.prepare_checkout(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(12, 0), Decimal("1.5")),
            True,
            "",
            False,
        )
        self.assertEqual(
            [(usage.package_id, usage.hours_applied) for usage in quote.package_usages],
            [("PKG-DEMO-S1-LOW", Decimal("0.5")), ("PKG-DEMO-S1-FULL", Decimal("1.0"))],
        )
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(12, 0), Decimal("1.5")),
            True,
            "",
            False,
        )
        self.assertEqual(booking.package_hours_applied, Decimal("1.5"))
        self.assertEqual(booking.room_payment_amount, Decimal("0.00"))
        packages = {
            package.package_id: package
            for package in self.context.funds_controller.list_packages(student.account_id)
        }
        self.assertEqual(packages["PKG-DEMO-S1-LOW"].hours_remaining, Decimal("0.0"))
        self.assertEqual(packages["PKG-DEMO-S1-FULL"].hours_remaining, Decimal("11.0"))
        package_transactions = [
            transaction
            for transaction in self.context.student_controller.transactions(student.account_id)
            if transaction.reference_id == booking.booking_id
            and transaction.transaction_type == TransactionType.PACKAGE_HOURS_USED
        ]
        self.assertEqual(len(package_transactions), 1)
        self.assertIn("0.5h from PKG-DEMO-S1-LOW", package_transactions[0].description)
        self.assertIn("1.0h from PKG-DEMO-S1-FULL", package_transactions[0].description)

    def test_newbie20_rejected_on_non_small_room(self):
        """Ensure NEWBIE20 is limited to eligible small-room bookings."""
        student = self.login_student1()
        slot = TimeSlot(date(2026, 5, 2), time(13, 0), Decimal("2.0"))
        with self.assertRaises(ValidationError):
            self.context.booking_controller.prepare_checkout(
                student.account_id,
                "ROOM-MEDIUM-1",
                slot,
                use_package=False,
                promo_code="NEWBIE20",
                equipment_requested=False,
            )

    def test_newbie20_first_use_and_reuse_prevention(self):
        """Ensure NEWBIE20 applies once and is not reusable by the same student."""
        student = self.login_student1()
        slot = TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0"))
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            slot,
            use_package=False,
            promo_code="NEWBIE20",
            equipment_requested=False,
        )
        self.assertEqual(booking.promo_discount, Decimal("2.00"))
        second_slot = TimeSlot(date(2026, 5, 3), time(10, 0), Decimal("1.0"))
        with self.assertRaises(ValidationError):
            self.context.booking_controller.prepare_checkout(
                student.account_id,
                "ROOM-SMALL-1",
                second_slot,
                use_package=False,
                promo_code="NEWBIE20",
                equipment_requested=False,
            )

    def test_newbie20_cannot_combine_with_package_hours_on_first_booking(self):
        """Ensure package-hour payment makes NEWBIE20 unavailable for that first booking."""
        student = self.login_student1()
        self.context.funds_controller.purchase_package(student.account_id)
        slot = TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0"))
        with self.assertRaisesRegex(ValidationError, "cannot be used with package hours"):
            self.context.booking_controller.prepare_checkout(
                student.account_id,
                "ROOM-SMALL-1",
                slot,
                use_package=True,
                promo_code="NEWBIE20",
                equipment_requested=False,
            )

        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            slot,
            use_package=True,
            promo_code="",
            equipment_requested=False,
        )
        self.assertEqual(booking.package_hours_applied, Decimal("1.0"))
        self.assertEqual(booking.promo_discount, Decimal("0.00"))

        second_slot = TimeSlot(date(2026, 5, 3), time(10, 0), Decimal("1.0"))
        with self.assertRaisesRegex(ValidationError, "first eligible small-room booking"):
            self.context.booking_controller.prepare_checkout(
                student.account_id,
                "ROOM-SMALL-1",
                second_slot,
                use_package=False,
                promo_code="NEWBIE20",
                equipment_requested=False,
            )
