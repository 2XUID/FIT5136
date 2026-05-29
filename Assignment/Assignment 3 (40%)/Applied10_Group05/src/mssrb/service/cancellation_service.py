"""
Manage student booking cancellation, refunds, strikes, and bans.

Cancellation logic belongs in the service layer because it combines booking
state, room type rules, internal funds, package-hour restoration, equipment
deposit refunds, and conduct consequences.
"""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from mssrb.entity.ban import BookingBan
from mssrb.entity.booking import Booking
from mssrb.entity.deposit import Deposit
from mssrb.entity.enums import BookingStatus, DepositStatus, TransactionType
from mssrb.entity.strike import Strike
from mssrb.repository.booking_repository import BookingRepository
from mssrb.repository.deposit_repository import DepositRepository
from mssrb.service.conduct_service import ConductService
from mssrb.service.funds_service import FundsService
from mssrb.service.package_service import PackageService
from mssrb.service.room_service import RoomService
from mssrb.util.clock import Clock
from mssrb.util.constants import (
    ROOM_TYPE_LATE_CANCEL_HOURS,
    ROOM_TYPE_LATE_CANCEL_REFUND_RATE,
    SECONDS_PER_HOUR,
    STRIKE_LIMIT,
)
from mssrb.util.exceptions import NotFoundError, ValidationError
from mssrb.util.money import money


@dataclass(frozen=True)
class CancellationOutcome:
    """
    Hold calculated cancellation values shared by preview and commit paths.

    The object keeps refund, package restoration, deposit refund, and late
    cancellation values together so preview and commit use the same calculation.
    """

    booking: Booking
    now: datetime
    is_late: bool
    cash_refund: Decimal
    package_hours_restored: Decimal
    deposit_refund: Decimal
    held_deposit: Deposit | None


class CancellationService:
    """
    Coordinate cancellation side effects for confirmed future bookings.

    Late cancellation creates one conduct strike. Late-cancellation and no-show
    conduct strikes share the three-strike booking ban threshold.
    """

    def __init__(
        self,
        booking_repository: BookingRepository,
        deposit_repository: DepositRepository,
        conduct_service: ConductService,
        room_service: RoomService,
        funds_service: FundsService,
        package_service: PackageService,
        clock: Clock,
    ) -> None:
        """
        Create a cancellation service with booking, deposit, and payment helpers.

        Repositories persist booking/deposit status changes. Injected services
        handle conduct consequences, room-type rules, refunds, package-hour
        restoration, and the current clock.
        """
        self.booking_repository = booking_repository
        self.deposit_repository = deposit_repository
        self.conduct_service = conduct_service
        self.room_service = room_service
        self.funds_service = funds_service
        self.package_service = package_service
        self.clock = clock

    def list_cancellable_bookings(self, student_account_id: str) -> list[Booking]:
        """
        Return future confirmed bookings that the student can cancel.

        student_account_id selects the student's bookings. The returned list
        excludes past bookings and non-confirmed statuses.
        """
        now = self.clock.now()
        return [
            booking
            for booking in self.booking_repository.list_bookings()
            if booking.student_account_id == student_account_id
            and booking.status == BookingStatus.CONFIRMED
            and booking.time_slot.start_datetime > now
        ]

    def list_strikes(self, student_account_id: str) -> list[Strike]:
        """
        Return conduct strike records for student status/history views.

        student_account_id selects the student's saved conduct records.
        """
        return self.conduct_service.list_strikes(student_account_id)

    def list_bans(self, student_account_id: str) -> list[BookingBan]:
        """
        Return booking ban records for student status/history views.

        student_account_id selects the student's saved booking ban records.
        """
        return self.conduct_service.list_bans(student_account_id)

    def cancel_booking(self, student_account_id: str, booking_id: str) -> dict[str, object]:
        """
        Cancel a student's own upcoming confirmed booking.

        The method calculates refund eligibility, restores package hours when
        applicable, refunds any held equipment deposit, marks the booking
        cancelled, and records strike/ban outcomes for late cancellation.
        """
        outcome = self._cancellation_outcome(student_account_id, booking_id)

        # Refunds and entitlement restoration are applied before status change so
        # any failure leaves the booking in its original confirmed state.
        if outcome.cash_refund > Decimal("0.00"):
            self.funds_service.credit(
                student_account_id,
                outcome.cash_refund,
                TransactionType.BOOKING_REFUND,
                outcome.booking.booking_id,
                "Booking cancellation refund",
            )
        if outcome.package_hours_restored > Decimal("0.0"):
            self.package_service.restore_hours(student_account_id, outcome.package_hours_restored)
            student = self.funds_service.get_student(student_account_id)
            self.funds_service.record_transaction(
                student,
                TransactionType.PACKAGE_HOURS_RESTORED,
                Decimal("0.00"),
                outcome.booking.booking_id,
                f"Restored {outcome.package_hours_restored} package hours after cancellation",
            )
        if outcome.held_deposit:
            # Equipment deposit is refunded independently from room-payment
            # cancellation penalties because it was only a damage hold.
            outcome.held_deposit.status = DepositStatus.REFUNDED
            outcome.held_deposit.refunded_at = outcome.now
            self.deposit_repository.save_deposit(outcome.held_deposit)
            self.funds_service.credit(
                student_account_id,
                outcome.deposit_refund,
                TransactionType.EQUIPMENT_DEPOSIT_REFUND,
                outcome.held_deposit.deposit_id,
                "Equipment deposit refunded after booking cancellation",
            )

        outcome.booking.status = BookingStatus.CANCELLED
        self.booking_repository.save_booking(outcome.booking)
        ban = None
        strike = None
        if outcome.is_late:
            # No-show strikes are created by AdminService when attendance is
            # recorded; cancellation only owns late-cancellation conduct.
            strike, ban = self.conduct_service.record_late_cancellation(
                student_account_id,
                outcome.booking.booking_id,
                outcome.now,
            )
        return {
            "booking": outcome.booking,
            "is_late": outcome.is_late,
            "cash_refund": outcome.cash_refund,
            "package_hours_restored": outcome.package_hours_restored,
            "deposit_refund": outcome.deposit_refund,
            "strike": strike,
            "ban": ban,
        }

    def preview_cancellation(self, student_account_id: str, booking_id: str) -> dict[str, object]:
        """
        Calculate cancellation outcomes without changing persisted records.

        The terminal boundary uses this before asking for final confirmation so
        students can review refund, package restoration, deposit refund, strike,
        and possible ban consequences before cancellation is committed.
        """
        outcome = self._cancellation_outcome(student_account_id, booking_id)
        current_strike_count = self.conduct_service.current_strike_count(student_account_id, outcome.now.date())
        future_strike_count = current_strike_count + 1 if outcome.is_late else current_strike_count
        return {
            "booking": outcome.booking,
            "is_late": outcome.is_late,
            "cash_refund": outcome.cash_refund,
            "package_hours_restored": outcome.package_hours_restored,
            "deposit_refund": outcome.deposit_refund,
            "will_create_strike": outcome.is_late,
            "will_create_ban": outcome.is_late and future_strike_count >= STRIKE_LIMIT,
        }

    def _cancellation_outcome(self, student_account_id: str, booking_id: str) -> CancellationOutcome:
        """
        Calculate shared cancellation preview/commit values without mutation.

        student_account_id must own booking_id. The returned CancellationOutcome
        contains refund, package restoration, deposit refund, and late-strike
        flags but does not write CSV state.
        """
        booking = self.booking_repository.find_by_id(booking_id)
        if booking is None:
            raise NotFoundError("Booking not found.")
        if booking.student_account_id != student_account_id:
            raise ValidationError("Students can only cancel their own bookings.")
        if booking.status != BookingStatus.CONFIRMED:
            raise ValidationError("Only upcoming confirmed bookings can be cancelled.")
        now = self.clock.now()
        if booking.time_slot.start_datetime <= now:
            raise ValidationError("Only upcoming bookings can be cancelled.")

        room = self.room_service.get_room(booking.room_id)
        late_threshold = ROOM_TYPE_LATE_CANCEL_HOURS[room.room_type]
        hours_until_start = Decimal(
            str((booking.time_slot.start_datetime - now).total_seconds() / SECONDS_PER_HOUR)
        )
        is_late = hours_until_start < late_threshold
        # The same room-type refund rate is applied to cash and package hours so
        # mixed-payment bookings lose the correct proportion of each component.
        refund_rate = ROOM_TYPE_LATE_CANCEL_REFUND_RATE[room.room_type] if is_late else Decimal("1.00")
        cash_refund = money(booking.room_payment_amount * refund_rate)
        package_hours_restore = (booking.package_hours_applied * refund_rate).quantize(Decimal("0.1"))
        held_deposit = self._held_deposit_for(booking)
        deposit_refund = held_deposit.amount if held_deposit else Decimal("0.00")
        return CancellationOutcome(
            booking=booking,
            now=now,
            is_late=is_late,
            cash_refund=cash_refund,
            package_hours_restored=package_hours_restore,
            deposit_refund=deposit_refund,
            held_deposit=held_deposit,
        )

    def _held_deposit_for(self, booking: Booking) -> Deposit | None:
        """
        Return the held deposit for a booking, if cancellation should refund one.

        booking supplies the deposit ID. A Deposit is returned only when the
        record exists and is still held.
        """
        if booking.deposit_id:
            deposit = self.deposit_repository.find_by_id(booking.deposit_id)
            if deposit and deposit.status == DepositStatus.HELD:
                return deposit
        return None
