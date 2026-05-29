"""
Seed and reset CSV data for MSSRB demonstrations and tests.

SeedService creates deterministic accounts, rooms, opening hours, and optional
demo activity without requiring external services or databases.
"""

from datetime import datetime, time, timedelta
from decimal import Decimal
from pathlib import Path

from mssrb.entity.admin import Admin
from mssrb.entity.ban import BookingBan
from mssrb.entity.booking import Booking
from mssrb.entity.deposit import Deposit
from mssrb.entity.enums import BanStatus, BookingStatus, DepositStatus, RoomType, StrikeType, TransactionType
from mssrb.entity.opening_hours import OpeningHours
from mssrb.entity.package import PackagePurchase
from mssrb.entity.room import Room
from mssrb.entity.strike import Strike
from mssrb.entity.student import Student
from mssrb.entity.time_slot import TimeSlot
from mssrb.entity.transaction import Transaction
from mssrb.repository.account_repository import AccountRepository
from mssrb.repository.booking_repository import BookingRepository
from mssrb.repository.deposit_repository import DepositRepository
from mssrb.repository.package_repository import PackageRepository
from mssrb.repository.promo_repository import PromoRepository
from mssrb.repository.room_repository import RoomRepository
from mssrb.repository.strike_repository import StrikeRepository
from mssrb.repository.transaction_repository import TransactionRepository
from mssrb.util.clock import Clock
from mssrb.util.constants import (
    DEFAULT_STUDENT_BALANCE,
    EQUIPMENT_DEPOSIT,
    PACKAGE_HOURS,
    PACKAGE_PRICE,
    ROOM_TYPE_STANDARD_EQUIPMENT,
    SEED_ADMIN_PASSWORD,
    SEED_STUDENT_PASSWORD,
)
from mssrb.util.money import money
from mssrb.util.security import hash_password


class SeedService:
    """
    Coordinate complete CSV reset and baseline data creation.

    The service writes directly through repositories because seeding is an
    application bootstrap operation, not an end-user workflow.
    """

    def __init__(self, data_dir: Path, clock: Clock) -> None:
        """
        Create a seed service with repository helpers for all CSV files.

        data_dir is the folder to reset or seed, and clock supplies deterministic
        timestamps for generated demo records.
        """
        self.data_dir = data_dir
        self.clock = clock
        self.accounts = AccountRepository(data_dir)
        self.rooms = RoomRepository(data_dir)
        self.bookings = BookingRepository(data_dir)
        self.transactions = TransactionRepository(data_dir)
        self.packages = PackageRepository(data_dir)
        self.promos = PromoRepository(data_dir)
        self.deposits = DepositRepository(data_dir)
        self.strikes = StrikeRepository(data_dir)

    def ensure_seed_data(self, include_demo_activity: bool = True) -> None:
        """
        Create seed data when required account and room CSV records are missing.

        Existing data is preserved so normal application startup does not erase
        user-created bookings or account balances.
        """
        if self.accounts.list_accounts() and self.rooms.list_rooms(include_inactive=True):
            return
        self.reset_data(include_demo_activity=include_demo_activity)

    def reset_data(self, include_demo_activity: bool = True) -> None:
        """
        Clear all CSV files and recreate deterministic seed records.

        This is used by the terminal reset option and tests. It intentionally
        rewrites CSV storage rather than adding partial demo data on top.
        """
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.accounts.csv.write_rows([])
        self.rooms.rooms_csv.write_rows([])
        self.rooms.opening_csv.write_rows([])
        self.bookings.csv.write_rows([])
        self.transactions.csv.write_rows([])
        self.packages.csv.write_rows([])
        self.promos.csv.write_rows([])
        self.deposits.csv.write_rows([])
        self.strikes.strikes_csv.write_rows([])
        self.strikes.bans_csv.write_rows([])
        self._seed_accounts(include_demo_activity)
        self._seed_rooms()
        if include_demo_activity:
            self._seed_demo_activity()

    def _seed_accounts(self, include_demo_activity: bool) -> None:
        """
        Create two student accounts and one admin account for demonstration.

        include_demo_activity adds extra student accounts and balances that
        match the optional demo history rows.
        """
        now = self.clock.now()
        student_balances = {
            "student-001": money(DEFAULT_STUDENT_BALANCE),
            "student-002": money(DEFAULT_STUDENT_BALANCE),
            "student-003": money(DEFAULT_STUDENT_BALANCE),
            "student-004": money(DEFAULT_STUDENT_BALANCE),
        }
        if include_demo_activity:
            # Balances mirror the demo transaction rows written in
            # _seed_demo_activity so profile/history screens have CSV evidence.
            student_balances["student-001"] = money(DEFAULT_STUDENT_BALANCE - Decimal("200.00"))
            student_balances["student-003"] = money(DEFAULT_STUDENT_BALANCE - Decimal("550.00"))
            student_balances["student-004"] = money(DEFAULT_STUDENT_BALANCE - Decimal("230.00"))

        demo_students = [
            ("student-001", "Ava", "Chen", "student1@student.monash.edu", "10000001", "0400000001"),
            ("student-002", "Liam", "Patel", "student2@student.monash.edu", "10000002", "0400000002"),
        ]
        if include_demo_activity:
            demo_students.extend(
                [
                    ("student-003", "Mia", "Nguyen", "student3@student.monash.edu", "10000003", "0400000003"),
                    ("student-004", "Noah", "Singh", "student4@student.monash.edu", "10000004", "0400000004"),
                ]
            )
        for account_id, first_name, last_name, email, student_id, phone in demo_students:
            self.accounts.add_account(
                Student(
                    account_id=account_id,
                    first_name=first_name,
                    last_name=last_name,
                    email=email,
                    password_hash=hash_password(SEED_STUDENT_PASSWORD),
                    created_at=now,
                    student_id=student_id,
                    phone=phone,
                    balance=student_balances[account_id],
                )
            )
        self.accounts.add_account(
            Admin(
                account_id="admin-001",
                first_name="Default",
                last_name="Admin",
                email="admin@monash.edu",
                password_hash=hash_password(SEED_ADMIN_PASSWORD),
                created_at=now,
                admin_id="A0001",
            )
        )

    def _seed_rooms(self) -> None:
        """
        Create the baseline small, medium, and large room catalogue.

        The method writes active room rows and matching full-week opening hours
        for each seeded room.
        """
        rooms = [
            Room(
                "ROOM-SMALL-1",
                "LTB-G12 Focus Room",
                "Learning and Teaching Building",
                "Clayton Campus, Ground Floor",
                RoomType.SMALL,
                2,
                ROOM_TYPE_STANDARD_EQUIPMENT[RoomType.SMALL],
                "Quiet room near library entrance",
            ),
            Room(
                "ROOM-MEDIUM-1",
                "Woodside-204 Collaboration Room",
                "Woodside Building",
                "Clayton Campus, Level 2",
                RoomType.MEDIUM,
                6,
                ROOM_TYPE_STANDARD_EQUIPMENT[RoomType.MEDIUM],
                "Wall whiteboard and natural light",
            ),
            Room(
                "ROOM-LARGE-1",
                "Caulfield-H801 Project Room",
                "H Building",
                "Caulfield Campus, Level 8",
                RoomType.LARGE,
                10,
                ROOM_TYPE_STANDARD_EQUIPMENT[RoomType.LARGE],
                "Built-in projector and large meeting table",
            ),
        ]
        for room in rooms:
            self.rooms.save_room(room)
            # Seeded rooms share full-week hours to keep demo scenarios easy to
            # reproduce while still exercising opening-hours persistence.
            self.rooms.replace_opening_hours(
                room.room_id,
                [
                    OpeningHours(room.room_id, weekday, time(8, 0), time(22, 0))
                    for weekday in range(7)
                ],
            )

    def _seed_demo_activity(self) -> None:
        """
        Add representative booking, package, deposit, transaction, strike, and ban rows.

        The demo records make history screens useful without requiring every
        workflow to be performed manually before inspecting CSV evidence.
        """
        now = self.clock.now().replace(microsecond=0)
        package_day = now.date() - timedelta(days=3)
        yesterday = now.date() - timedelta(days=1)
        in_two_days = now.date() + timedelta(days=2)
        in_three_days = now.date() + timedelta(days=3)
        late_start = (now + timedelta(minutes=25)).replace(second=0, microsecond=0)

        package_history = Booking(
            booking_id="BOOKING-DEMO-PACKAGE-HISTORY",
            student_account_id="student-001",
            room_id="ROOM-SMALL-1",
            time_slot=TimeSlot(package_day, time(8, 0), Decimal("11.5")),
            status=BookingStatus.CHECKED_OUT,
            room_charge=Decimal("115.00"),
            room_payment_amount=Decimal("0.00"),
            package_hours_applied=Decimal("11.5"),
            promo_code="",
            promo_discount=Decimal("0.00"),
            equipment_requested=False,
            deposit_id="",
            created_at=now - timedelta(days=3),
            check_in_at=datetime.combine(package_day, time(8, 0)),
            check_out_at=datetime.combine(package_day, time(19, 30)),
        )
        self.bookings.save_booking(package_history)
        self._save_package("PKG-DEMO-S1-LOW", "student-001", Decimal("0.5"), now - timedelta(days=4))
        self._save_package("PKG-DEMO-S1-FULL", "student-001", PACKAGE_HOURS, now - timedelta(days=2))
        self._add_transaction(
            "TX-DEMO-S1-PKG-1",
            "student-001",
            TransactionType.PACKAGE_PURCHASE,
            Decimal("-100.00"),
            Decimal("900.00"),
            "PKG-DEMO-S1-LOW",
            "Demo package purchase for package-history scenario",
            now - timedelta(days=4),
        )
        self._add_transaction(
            "TX-DEMO-S1-PKG-USED",
            "student-001",
            TransactionType.PACKAGE_HOURS_USED,
            Decimal("0.00"),
            Decimal("900.00"),
            package_history.booking_id,
            "Demo applied 11.5 package hours",
            datetime.combine(package_day, time(19, 30)),
        )
        self._add_transaction(
            "TX-DEMO-S1-PKG-2",
            "student-001",
            TransactionType.PACKAGE_PURCHASE,
            Decimal("-100.00"),
            Decimal("800.00"),
            "PKG-DEMO-S1-FULL",
            "Demo second package purchase for multiple-package use",
            now - timedelta(days=2),
        )

        checkout_booking = Booking(
            booking_id="BOOKING-DEMO-CHECKOUT",
            student_account_id="student-003",
            room_id="ROOM-SMALL-1",
            time_slot=TimeSlot(yesterday, time(8, 0), Decimal("1.0")),
            status=BookingStatus.CHECKED_IN,
            room_charge=Decimal("10.00"),
            room_payment_amount=Decimal("10.00"),
            package_hours_applied=Decimal("0.0"),
            promo_code="",
            promo_discount=Decimal("0.00"),
            equipment_requested=True,
            deposit_id="DEP-DEMO-CHECKOUT",
            created_at=now - timedelta(days=2),
            check_in_at=now - timedelta(days=1, hours=1),
        )
        self.bookings.save_booking(checkout_booking)
        self._save_deposit("DEP-DEMO-CHECKOUT", checkout_booking.booking_id, "student-003", now - timedelta(days=2))
        self._add_transaction(
            "TX-DEMO-S3-CHECKOUT-PAY",
            "student-003",
            TransactionType.BOOKING_PAYMENT,
            Decimal("-10.00"),
            Decimal("990.00"),
            checkout_booking.booking_id,
            "Demo checked-in booking payment",
            now - timedelta(days=2),
        )
        self._add_transaction(
            "TX-DEMO-S3-CHECKOUT-DEP",
            "student-003",
            TransactionType.EQUIPMENT_DEPOSIT_HOLD,
            Decimal("-100.00"),
            Decimal("890.00"),
            "DEP-DEMO-CHECKOUT",
            "Demo check-out equipment deposit hold",
            now - timedelta(days=2),
        )

        small_no_show = Booking(
            booking_id="BOOKING-DEMO-NOSHOW-SMALL",
            student_account_id="student-003",
            room_id="ROOM-SMALL-1",
            time_slot=TimeSlot(yesterday, time(10, 0), Decimal("1.0")),
            status=BookingStatus.CONFIRMED,
            room_charge=Decimal("10.00"),
            room_payment_amount=Decimal("0.00"),
            package_hours_applied=Decimal("1.0"),
            promo_code="",
            promo_discount=Decimal("0.00"),
            equipment_requested=True,
            deposit_id="DEP-DEMO-NOSHOW-SMALL",
            created_at=now - timedelta(days=2),
        )
        medium_no_show = Booking(
            booking_id="BOOKING-DEMO-NOSHOW-MEDIUM",
            student_account_id="student-003",
            room_id="ROOM-MEDIUM-1",
            time_slot=TimeSlot(yesterday, time(12, 0), Decimal("2.0")),
            status=BookingStatus.CONFIRMED,
            room_charge=Decimal("80.00"),
            room_payment_amount=Decimal("80.00"),
            package_hours_applied=Decimal("0.0"),
            promo_code="",
            promo_discount=Decimal("0.00"),
            equipment_requested=False,
            deposit_id="",
            created_at=now - timedelta(days=2),
        )
        large_no_show = Booking(
            booking_id="BOOKING-DEMO-NOSHOW-LARGE",
            student_account_id="student-003",
            room_id="ROOM-LARGE-1",
            time_slot=TimeSlot(yesterday, time(15, 0), Decimal("2.0")),
            status=BookingStatus.CONFIRMED,
            room_charge=Decimal("160.00"),
            room_payment_amount=Decimal("160.00"),
            package_hours_applied=Decimal("0.0"),
            promo_code="",
            promo_discount=Decimal("0.00"),
            equipment_requested=False,
            deposit_id="",
            created_at=now - timedelta(days=2),
        )
        for booking in (small_no_show, medium_no_show, large_no_show):
            self.bookings.save_booking(booking)
        self._save_package("PKG-DEMO-S3-NOSHOW", "student-003", Decimal("11.0"), now - timedelta(days=2))
        self._save_deposit("DEP-DEMO-NOSHOW-SMALL", small_no_show.booking_id, "student-003", now - timedelta(days=2))
        self._add_transaction(
            "TX-DEMO-S3-PKG",
            "student-003",
            TransactionType.PACKAGE_PURCHASE,
            Decimal("-100.00"),
            Decimal("790.00"),
            "PKG-DEMO-S3-NOSHOW",
            "Demo no-show package purchase",
            now - timedelta(days=2),
        )
        self._add_transaction(
            "TX-DEMO-S3-PKG-USED",
            "student-003",
            TransactionType.PACKAGE_HOURS_USED,
            Decimal("0.00"),
            Decimal("790.00"),
            small_no_show.booking_id,
            "Demo applied 1.0 package hour to no-show booking",
            now - timedelta(days=2),
        )
        self._add_transaction(
            "TX-DEMO-S3-NOSHOW-DEP",
            "student-003",
            TransactionType.EQUIPMENT_DEPOSIT_HOLD,
            Decimal("-100.00"),
            Decimal("690.00"),
            "DEP-DEMO-NOSHOW-SMALL",
            "Demo no-show equipment deposit hold",
            now - timedelta(days=2),
        )
        self._add_transaction(
            "TX-DEMO-S3-MEDIUM-PAY",
            "student-003",
            TransactionType.BOOKING_PAYMENT,
            Decimal("-80.00"),
            Decimal("610.00"),
            medium_no_show.booking_id,
            "Demo medium no-show room payment",
            now - timedelta(days=2),
        )
        self._add_transaction(
            "TX-DEMO-S3-LARGE-PAY",
            "student-003",
            TransactionType.BOOKING_PAYMENT,
            Decimal("-160.00"),
            Decimal("450.00"),
            large_no_show.booking_id,
            "Demo large no-show room payment",
            now - timedelta(days=2),
        )

        cancel_decline = Booking(
            booking_id="BOOKING-DEMO-CANCEL-DECLINE",
            student_account_id="student-004",
            room_id="ROOM-SMALL-1",
            time_slot=TimeSlot(in_two_days, time(10, 0), Decimal("1.0")),
            status=BookingStatus.CONFIRMED,
            room_charge=Decimal("10.00"),
            room_payment_amount=Decimal("10.00"),
            package_hours_applied=Decimal("0.0"),
            promo_code="",
            promo_discount=Decimal("0.00"),
            equipment_requested=True,
            deposit_id="DEP-DEMO-CANCEL-DECLINE",
            created_at=now,
        )
        cancel_ontime = Booking(
            booking_id="BOOKING-DEMO-CANCEL-ONTIME",
            student_account_id="student-004",
            room_id="ROOM-SMALL-1",
            time_slot=TimeSlot(in_three_days, time(11, 0), Decimal("1.0")),
            status=BookingStatus.CONFIRMED,
            room_charge=Decimal("10.00"),
            room_payment_amount=Decimal("10.00"),
            package_hours_applied=Decimal("0.0"),
            promo_code="",
            promo_discount=Decimal("0.00"),
            equipment_requested=True,
            deposit_id="DEP-DEMO-CANCEL-ONTIME",
            created_at=now,
        )
        ban_trigger = Booking(
            booking_id="BOOKING-DEMO-BAN-TRIGGER",
            student_account_id="student-004",
            room_id="ROOM-SMALL-1",
            time_slot=TimeSlot(late_start.date(), late_start.time(), Decimal("1.0")),
            status=BookingStatus.CONFIRMED,
            room_charge=Decimal("10.00"),
            room_payment_amount=Decimal("10.00"),
            package_hours_applied=Decimal("0.0"),
            promo_code="",
            promo_discount=Decimal("0.00"),
            equipment_requested=False,
            deposit_id="",
            created_at=now,
        )
        for booking in (cancel_decline, cancel_ontime, ban_trigger):
            self.bookings.save_booking(booking)
        self._save_deposit("DEP-DEMO-CANCEL-DECLINE", cancel_decline.booking_id, "student-004", now)
        self._save_deposit("DEP-DEMO-CANCEL-ONTIME", cancel_ontime.booking_id, "student-004", now)
        self._add_transaction(
            "TX-DEMO-S4-DECLINE-PAY",
            "student-004",
            TransactionType.BOOKING_PAYMENT,
            Decimal("-10.00"),
            Decimal("990.00"),
            cancel_decline.booking_id,
            "Demo cancellation-decline room payment",
            now,
        )
        self._add_transaction(
            "TX-DEMO-S4-DECLINE-DEP",
            "student-004",
            TransactionType.EQUIPMENT_DEPOSIT_HOLD,
            Decimal("-100.00"),
            Decimal("890.00"),
            "DEP-DEMO-CANCEL-DECLINE",
            "Demo cancellation-decline deposit hold",
            now,
        )
        self._add_transaction(
            "TX-DEMO-S4-ONTIME-PAY",
            "student-004",
            TransactionType.BOOKING_PAYMENT,
            Decimal("-10.00"),
            Decimal("880.00"),
            cancel_ontime.booking_id,
            "Demo on-time cancellation room payment",
            now,
        )
        self._add_transaction(
            "TX-DEMO-S4-ONTIME-DEP",
            "student-004",
            TransactionType.EQUIPMENT_DEPOSIT_HOLD,
            Decimal("-100.00"),
            Decimal("780.00"),
            "DEP-DEMO-CANCEL-ONTIME",
            "Demo on-time cancellation deposit hold",
            now,
        )
        self._add_transaction(
            "TX-DEMO-S4-BANTRIGGER-PAY",
            "student-004",
            TransactionType.BOOKING_PAYMENT,
            Decimal("-10.00"),
            Decimal("770.00"),
            ban_trigger.booking_id,
            "Demo ban-trigger late-cancellation payment",
            now,
        )

        for index in range(3):
            self.strikes.add_strike(
                Strike(
                    strike_id=f"STRIKE-DEMO-S2-{index + 1}",
                    student_account_id="student-002",
                    strike_type=StrikeType.LATE_CANCELLATION,
                    occurred_at=now - timedelta(days=3 - index),
                    reason="Demo existing late-cancellation strike",
                )
            )
        self.strikes.save_ban(
            BookingBan(
                ban_id="BAN-DEMO-S2-ACTIVE",
                student_account_id="student-002",
                start_date=now.date(),
                end_date=now.date() + timedelta(days=90),
                status=BanStatus.ACTIVE,
                reason="Demo 3-strike booking ban",
            )
        )
        for index in range(2):
            self.strikes.add_strike(
                Strike(
                    strike_id=f"STRIKE-DEMO-S4-{index + 1}",
                    student_account_id="student-004",
                    strike_type=StrikeType.LATE_CANCELLATION,
                    occurred_at=now - timedelta(days=2 - index),
                    reason="Demo pre-ban late-cancellation strike",
                )
            )

    def _save_package(
        self,
        package_id: str,
        student_account_id: str,
        hours_remaining: Decimal,
        purchased_at: datetime,
    ) -> None:
        """
        Persist one demo package record.

        The parameters map directly to the saved package row. purchased_hours
        and price use the fixed package constants.
        """
        self.packages.save_package(
            PackagePurchase(
                package_id=package_id,
                student_account_id=student_account_id,
                purchased_hours=PACKAGE_HOURS,
                hours_remaining=hours_remaining,
                price=PACKAGE_PRICE,
                purchased_at=purchased_at,
            )
        )

    def _save_deposit(self, deposit_id: str, booking_id: str, student_account_id: str, held_at: datetime) -> None:
        """
        Persist one held demo equipment deposit.

        deposit_id, booking_id, and student_account_id connect the deposit to a
        booking, and held_at supplies the saved hold timestamp.
        """
        self.deposits.save_deposit(
            Deposit(
                deposit_id=deposit_id,
                booking_id=booking_id,
                student_account_id=student_account_id,
                amount=money(EQUIPMENT_DEPOSIT),
                status=DepositStatus.HELD,
                held_at=held_at,
            )
        )

    def _add_transaction(
        self,
        transaction_id: str,
        student_account_id: str,
        transaction_type: TransactionType,
        amount: Decimal,
        balance_after: Decimal,
        reference_id: str,
        description: str,
        occurred_at: datetime,
    ) -> None:
        """
        Append one demo transaction row.

        The parameters map directly to the transaction CSV fields and are used
        to build one Transaction entity before saving.
        """
        self.transactions.add_transaction(
            Transaction(
                transaction_id=transaction_id,
                student_account_id=student_account_id,
                transaction_type=transaction_type,
                amount=amount,
                balance_after=balance_after,
                occurred_at=occurred_at,
                reference_id=reference_id,
                description=description,
            )
        )
