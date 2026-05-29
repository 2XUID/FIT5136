"""Cover service, repository, and controller edge branches not hit by main flows."""

from datetime import date, datetime, time
from decimal import Decimal

from test_utils import MSSRBTestCase

from mssrb.entity.ban import BookingBan
from mssrb.entity.booking import Booking
from mssrb.entity.enums import BanStatus, BookingStatus, DepositStatus, Role, RoomType, StrikeType, TransactionType
from mssrb.entity.opening_hours import OpeningHours
from mssrb.entity.package import PackagePurchase
from mssrb.entity.strike import Strike
from mssrb.entity.student import Student
from mssrb.entity.time_slot import TimeSlot
from mssrb.repository.account_repository import AccountRepository
from mssrb.repository.booking_repository import BookingRepository
from mssrb.repository.deposit_repository import DepositRepository
from mssrb.repository.package_repository import PackageRepository
from mssrb.repository.room_repository import RoomRepository
from mssrb.repository.strike_repository import StrikeRepository
from mssrb.service.room_service import opening_hours_for_week
from mssrb.util.exceptions import ConflictError, InsufficientFundsError, NotFoundError, ValidationError


class ServiceEdgeTests(MSSRBTestCase):
    """Exercise service edges with real CSV repositories and fixed time."""

    def test_controller_facades_delegate_less_common_methods(self):
        """Ensure simple controller pass-through methods remain wired."""
        rooms = self.context.admin_controller.list_rooms()
        bookings = self.context.admin_controller.sorted_bookings([], None)
        transactions = self.context.funds_controller.list_transactions("student-001")
        packages = self.context.funds_controller.list_packages("student-001")
        profile = self.context.student_controller.profile("student-001")
        student_bookings = self.context.student_controller.bookings("student-001")
        strikes = self.context.student_controller.strikes("student-001")
        bans = self.context.student_controller.bans("student-001")
        self.context.booking_controller.validate_booking_duration(Decimal("1.0"), RoomType.SMALL)

        self.assertGreaterEqual(len(rooms), 3)
        self.assertEqual(bookings, [])
        self.assertEqual(transactions, [])
        self.assertEqual(packages, [])
        self.assertEqual(profile.email, "student1@student.monash.edu")
        self.assertEqual(student_bookings, [])
        self.assertEqual(strikes, [])
        self.assertEqual(bans, [])

    def test_auth_service_default_admin_existing_conflict_and_non_student_update(self):
        """Cover default-admin reuse, student-email conflict, and non-student profile update."""
        service = self.context.auth_controller.auth_service
        admin = self.login_admin()

        registered = service.register_with_role(
            Role.STUDENT,
            "Role",
            "Student",
            "87654321",
            "role.student@student.monash.edu",
            "Student123",
            "0499888777",
        )
        self.assertEqual(registered.email, "role.student@student.monash.edu")

        created = service.create_default_admin("New", "Admin", "newadmin@monash.edu", "Admin1234!", "admin-999")
        self.assertEqual(created.email, "newadmin@monash.edu")

        reused = service.create_default_admin("Admin", "User", "admin@monash.edu", "Admin1234!", "admin-001")
        self.assertEqual(reused.account_id, admin.account_id)

        AccountRepository(self.data_dir).add_account(
            Student(
                account_id="student-conflict",
                first_name="Conflict",
                last_name="Student",
                email="conflict@monash.edu",
                password_hash="hash",
                created_at=self.clock.now(),
                student_id="99999999",
                phone="0499000000",
                balance=Decimal("0.00"),
            )
        )
        with self.assertRaisesRegex(ValidationError, "conflicts"):
            service.create_default_admin("Bad", "Admin", "conflict@monash.edu", "Admin1234!", "admin-002")
        with self.assertRaisesRegex(ValidationError, "Only students"):
            service.update_student_phone(admin.account_id, "0499000000")

    def test_repositories_find_missing_records_save_append_and_generate_ids(self):
        """Cover repository not-found helpers, append-on-save, and static ID generation methods."""
        account_repo = AccountRepository(self.data_dir)
        self.assertIsNone(account_repo.find_by_id("missing"))
        self.assertIsNone(BookingRepository(self.data_dir).find_by_id("missing"))
        self.assertIsNone(DepositRepository(self.data_dir).find_by_id("missing"))
        self.assertIsNone(RoomRepository(self.data_dir).find_by_id("missing"))

        account_repo.save_account(
            Student(
                account_id="student-save-append",
                first_name="Save",
                last_name="Append",
                email="save.append@student.monash.edu",
                password_hash="hash",
                created_at=self.clock.now(),
                student_id="88888888",
                phone="0499123456",
                balance=Decimal("0.00"),
            )
        )
        self.assertIsNotNone(account_repo.find_by_id("student-save-append"))

        self.assertTrue(AccountRepository.new_account_id(Role.STUDENT).startswith("student-"))
        self.assertTrue(BookingRepository.new_booking_id().startswith("booking-"))
        self.assertTrue(DepositRepository.new_deposit_id().startswith("dep-"))
        self.assertTrue(RoomRepository.new_room_id().startswith("room-"))

    def test_admin_service_errors_and_deposit_settlement_edges(self):
        """Cover admin not-found/status errors and full deposit retention."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            True,
        )

        with self.assertRaises(NotFoundError):
            self.context.admin_controller.check_in("missing")
        with self.assertRaises(NotFoundError):
            self.context.admin_controller.check_out("missing")
        with self.assertRaises(NotFoundError):
            self.context.admin_controller.mark_no_show("missing")
        with self.assertRaises(NotFoundError):
            self.context.admin_controller.confirm_show("missing")
        with self.assertRaises(ValidationError):
            self.context.admin_controller.check_out(booking.booking_id)
        with self.assertRaises(ValidationError):
            self.context.admin_controller.mark_no_show(booking.booking_id)
        with self.assertRaises(ValidationError):
            self.context.admin_controller.confirm_show(booking.booking_id)

        repo = BookingRepository(self.data_dir)
        booking.status = BookingStatus.CANCELLED
        repo.save_booking(booking)
        with self.assertRaises(ValidationError):
            self.context.admin_controller.check_in(booking.booking_id)
        with self.assertRaises(ValidationError):
            self.context.admin_controller.mark_no_show(booking.booking_id)
        with self.assertRaises(ValidationError):
            self.context.admin_controller.confirm_show(booking.booking_id)
        booking.status = BookingStatus.CONFIRMED
        repo.save_booking(booking)

        self.clock.set_now(datetime(2026, 5, 2, 10, 5, 0))
        self.context.admin_controller.check_in(booking.booking_id)
        self.context.admin_controller.check_out(booking.booking_id, False, Decimal("150.00"), "")
        deposit = DepositRepository(self.data_dir).find_by_id(booking.deposit_id)
        self.assertEqual(deposit.status, DepositStatus.FULLY_DEDUCTED)
        self.assertEqual(deposit.damage_deducted, Decimal("100.00"))

    def test_admin_service_missing_deposit_and_no_deposit_refund_paths(self):
        """Cover missing and absent held-deposit branches."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(12, 0), Decimal("1.0")),
            False,
            "",
            True,
        )
        repo = BookingRepository(self.data_dir)
        booking.deposit_id = "missing-deposit"
        repo.save_booking(booking)
        self.clock.set_now(datetime(2026, 5, 2, 12, 5, 0))
        self.context.admin_controller.check_in(booking.booking_id)

        with self.assertRaises(NotFoundError):
            self.context.admin_controller.check_out(booking.booking_id)

        no_deposit_booking = Booking(
            booking_id="manual-no-deposit",
            student_account_id=student.account_id,
            room_id="ROOM-SMALL-1",
            time_slot=TimeSlot(date(2026, 5, 2), time(14, 0), Decimal("1.0")),
            status=BookingStatus.CONFIRMED,
            room_charge=Decimal("10.00"),
            room_payment_amount=Decimal("10.00"),
            package_hours_applied=Decimal("0.0"),
            promo_code="",
            promo_discount=Decimal("0.00"),
            equipment_requested=False,
            deposit_id="",
            created_at=self.clock.now(),
        )
        repo.save_booking(no_deposit_booking)
        self.clock.set_now(datetime(2026, 5, 2, 14, 45, 0))
        result = self.context.admin_controller.mark_no_show(no_deposit_booking.booking_id)
        self.assertEqual(result["deposit_refund"], Decimal("0.00"))

        refunded_deposit_booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 3), time(10, 0), Decimal("1.0")),
            False,
            "",
            True,
        )
        deposit = DepositRepository(self.data_dir).find_by_id(refunded_deposit_booking.deposit_id)
        deposit.status = DepositStatus.REFUNDED
        DepositRepository(self.data_dir).save_deposit(deposit)
        self.clock.set_now(refunded_deposit_booking.time_slot.end_datetime)
        result = self.context.admin_controller.mark_no_show(refunded_deposit_booking.booking_id)
        self.assertEqual(result["deposit_refund"], Decimal("0.00"))

    def test_booking_service_rejects_bad_promo_and_allows_first_promo_with_other_bookings(self):
        """Cover unsupported promo and first-use eligibility when other students have bookings."""
        student1 = self.login_student1()
        student2 = self.login_student2()

        self.context.booking_controller.confirm_booking(
            student1.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            False,
        )

        with self.assertRaisesRegex(ValidationError, "Unsupported promo"):
            self.context.booking_controller.prepare_checkout(
                student1.account_id,
                "ROOM-SMALL-1",
                TimeSlot(date(2026, 5, 2), time(12, 0), Decimal("1.0")),
                False,
                "BADPROMO",
                False,
            )

        quote = self.context.booking_controller.prepare_checkout(
            student2.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(13, 0), Decimal("1.0")),
            False,
            "NEWBIE20",
            False,
        )
        self.assertEqual(quote.promo_discount, Decimal("2.00"))

    def test_checkout_service_defensively_ignores_package_for_non_small_rooms(self):
        """Cover direct quote calculation when package use is requested for a non-small room."""
        room = self.context.room_controller.room_details("ROOM-MEDIUM-1")[0]
        quote = self.context.booking_controller.booking_service.checkout_service.calculate_quote(
            "student-001",
            room,
            Decimal("2.0"),
            available_package_hours=Decimal("12.0"),
            use_package=True,
            promo_code="",
            promo_eligible=False,
            equipment_requested=False,
        )

        self.assertEqual(quote.package_hours_applied, Decimal("0.0"))
        self.assertEqual(quote.total_due, Decimal("80.00"))

    def test_room_service_create_search_update_conflict_and_checked_in_delete_block(self):
        """Cover room creation, all search filters, opening-hour conflict, and checked-in deletion block."""
        room = self.context.admin_controller.create_room(
            "New Focus",
            "Library",
            "Level 1",
            RoomType.SMALL,
            1,
            "Quiet",
            [OpeningHours("", weekday, time(8, 0), time(18, 0)) for weekday in range(7)],
        )
        results = self.context.room_controller.search_rooms(
            building="lib",
            location="level",
            room_type=RoomType.SMALL,
            capacity=1,
            booking_date=date(2026, 5, 2),
            start_time=time(9, 0),
            duration_hours=Decimal("1.0"),
        )
        self.assertIn(room.room_id, [item.room_id for item in results])

        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            room.room_id,
            TimeSlot(date(2026, 5, 2), time(9, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        with self.assertRaises(ConflictError):
            self.context.admin_controller.update_opening_hours(
                room.room_id,
                [OpeningHours(room.room_id, weekday, time(12, 0), time(18, 0)) for weekday in range(7)],
            )
        student2 = self.login_student2()
        self.context.booking_controller.confirm_booking(
            student2.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        self.context.admin_controller.update_opening_hours(
            room.room_id,
            [OpeningHours(room.room_id, weekday, time(8, 0), time(18, 0)) for weekday in range(7)],
        )
        self.clock.set_now(datetime(2026, 5, 2, 9, 5, 0))
        self.context.admin_controller.check_in(booking.booking_id)
        with self.assertRaises(ConflictError):
            self.context.admin_controller.delete_room(room.room_id)

    def test_room_service_inactive_and_unavailable_helpers(self):
        """Cover inactive/missing room and helper availability branches."""
        room_repo = RoomRepository(self.data_dir)
        room = room_repo.find_by_id("ROOM-SMALL-1")
        room.active = False
        room_repo.save_room(room)

        with self.assertRaises(NotFoundError):
            self.context.room_controller.room_details("ROOM-SMALL-1")
        self.assertFalse(
            self.context.room_controller.room_service.is_available(
                "ROOM-SMALL-1",
                TimeSlot(date(2026, 5, 2), time(8, 0), Decimal("1.0")),
            )
        )

        hours = opening_hours_for_week("ROOM-SMALL-1", time(8, 0), time(18, 0))
        self.assertEqual(len(hours), 7)
        self.assertEqual(hours[0].room_id, "ROOM-SMALL-1")

    def test_room_service_rejects_outside_hours_and_duplicate_bookings(self):
        """Cover explicit opening-hour and duplicate-booking guards."""
        student = self.login_student1()
        slot = TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0"))
        self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            slot,
            False,
            "",
            False,
        )

        with self.assertRaisesRegex(ValidationError, "outside room opening hours"):
            self.context.room_controller.room_service.validate_available(
                "ROOM-SMALL-1",
                TimeSlot(date(2026, 5, 2), time(7, 0), Decimal("1.0")),
                student.account_id,
            )
        with self.assertRaisesRegex(ConflictError, "Duplicate booking"):
            self.context.room_controller.room_service.validate_available("ROOM-SMALL-1", slot, student.account_id)

    def test_package_service_zero_skips_invalid_insufficient_and_no_package_restore(self):
        """Cover package no-op, zero-record skip, invalid room type, insufficient hours, and restore without records."""
        service = self.context.funds_controller.package_service
        package_repo = PackageRepository(self.data_dir)

        self.assertEqual(service.plan_usage("student-001", Decimal("0.0"), RoomType.SMALL), ())
        with self.assertRaisesRegex(ValidationError, "small room"):
            service.plan_usage("student-001", Decimal("1.0"), RoomType.MEDIUM)
        with self.assertRaisesRegex(ValidationError, "Insufficient"):
            service.plan_usage("student-001", Decimal("1.0"), RoomType.SMALL)
        self.assertEqual(service.restore_hours("student-001", Decimal("0.0")), Decimal("0.0"))
        self.assertEqual(service.restore_hours("student-001", Decimal("1.0")), Decimal("0.0"))

        package_repo.save_package(
            PackagePurchase(
                "pkg-empty",
                "student-001",
                Decimal("12.0"),
                Decimal("0.0"),
                Decimal("100.00"),
                self.clock.now(),
            )
        )
        package_repo.save_package(
            PackagePurchase(
                "pkg-full",
                "student-001",
                Decimal("12.0"),
                Decimal("2.0"),
                Decimal("100.00"),
                self.clock.now(),
            )
        )
        usages = service.plan_usage("student-001", Decimal("1.0"), RoomType.SMALL)
        service.apply_usages("student-001", usages)
        self.assertEqual(sum((usage.hours_applied for usage in usages), Decimal("0.0")), Decimal("1.0"))
        self.assertEqual(package_repo.list_for_student("student-001")[1].hours_remaining, Decimal("1.0"))

    def test_cancellation_restores_package_hours_and_records_transaction(self):
        """Cover cancellation side effects for small-room package entitlement restoration."""
        student = self.login_student1()
        self.context.funds_controller.purchase_package(student.account_id)
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(15, 0), Decimal("1.0")),
            True,
            "",
            False,
        )

        outcome = self.context.booking_controller.cancel_booking(student.account_id, booking.booking_id)
        package_transactions = [
            tx
            for tx in self.context.student_controller.transactions(student.account_id)
            if tx.transaction_type == TransactionType.PACKAGE_HOURS_RESTORED
        ]

        self.assertEqual(outcome["package_hours_restored"], Decimal("1.0"))
        self.assertEqual(package_transactions[0].amount, Decimal("0.00"))

    def test_funds_service_student_zero_and_insufficient_edges(self):
        """Cover funds service non-student, zero-value, and insufficient-balance paths."""
        funds = self.context.funds_controller.funds_service
        admin = self.login_admin()

        with self.assertRaisesRegex(ValidationError, "Student account"):
            funds.get_student(admin.account_id)
        self.assertIsNone(funds.debit("student-001", Decimal("0.00"), TransactionType.BOOKING_PAYMENT, "x", "zero"))
        self.assertIsNone(funds.credit("student-001", Decimal("0.00"), TransactionType.BOOKING_REFUND, "x", "zero"))
        with self.assertRaises(InsufficientFundsError):
            funds.debit(
                "student-001",
                Decimal("10000.00"),
                TransactionType.BOOKING_PAYMENT,
                "x",
                "too much",
            )

    def test_conduct_service_expires_bans_and_resets_strike_window(self):
        """Cover lazy ban expiry and strike counting after a served ban."""
        repo = StrikeRepository(self.data_dir)
        repo.save_ban(
            BookingBan(
                "ban-old",
                "student-001",
                date(2026, 1, 1),
                date(2026, 1, 31),
                BanStatus.ACTIVE,
                "old ban",
            )
        )
        repo.add_strike(Strike("strike-old", "student-001", StrikeType.LATE_CANCELLATION, datetime(2026, 1, 2), "old"))
        repo.add_strike(Strike("strike-new", "student-001", StrikeType.LATE_CANCELLATION, datetime(2026, 2, 2), "new"))

        conduct = self.context.booking_controller.booking_service.conduct_service
        conduct.validate_booking_allowed("student-001", date(2026, 5, 1))

        self.assertEqual(repo.list_bans_for_student("student-001")[0].status, BanStatus.EXPIRED)
        self.assertEqual(conduct.current_strike_count("student-001", date(2026, 5, 1)), 1)

    def test_cancellation_service_error_and_deposit_edge_paths(self):
        """Cover missing, wrong-owner, non-confirmed, past, and non-held deposit cancellation paths."""
        student1 = self.login_student1()
        student2 = self.login_student2()
        booking = self.context.booking_controller.confirm_booking(
            student1.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            True,
        )

        with self.assertRaises(NotFoundError):
            self.context.booking_controller.preview_cancellation(student1.account_id, "missing")
        with self.assertRaisesRegex(ValidationError, "own bookings"):
            self.context.booking_controller.preview_cancellation(student2.account_id, booking.booking_id)

        deposit = DepositRepository(self.data_dir).find_by_id(booking.deposit_id)
        deposit.status = DepositStatus.REFUNDED
        DepositRepository(self.data_dir).save_deposit(deposit)
        preview = self.context.booking_controller.preview_cancellation(student1.account_id, booking.booking_id)
        self.assertEqual(preview["deposit_refund"], Decimal("0.00"))

        repo = BookingRepository(self.data_dir)
        booking.status = BookingStatus.CHECKED_OUT
        repo.save_booking(booking)
        with self.assertRaisesRegex(ValidationError, "confirmed"):
            self.context.booking_controller.preview_cancellation(student1.account_id, booking.booking_id)

        booking.status = BookingStatus.CONFIRMED
        booking.time_slot = TimeSlot(date(2026, 5, 1), time(8, 0), Decimal("1.0"))
        repo.save_booking(booking)
        with self.assertRaisesRegex(ValidationError, "upcoming"):
            self.context.booking_controller.preview_cancellation(student1.account_id, booking.booking_id)
