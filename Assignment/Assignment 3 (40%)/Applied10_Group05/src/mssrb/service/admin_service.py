"""
Manage admin booking-status workflows for MSSRB.

AdminService handles check-in, check-out, no-show, deposit outcomes, and room
management delegation while keeping terminal menu code free of business rules.
"""

from decimal import Decimal

from mssrb.entity.booking import Booking
from mssrb.entity.enums import BookingStatus, DepositStatus, RoomType, TransactionType
from mssrb.entity.opening_hours import OpeningHours
from mssrb.entity.room import Room
from mssrb.repository.booking_repository import BookingRepository
from mssrb.repository.deposit_repository import DepositRepository
from mssrb.service.conduct_service import ConductService
from mssrb.service.funds_service import FundsService
from mssrb.service.package_service import PackageService
from mssrb.service.room_service import RoomService
from mssrb.util.clock import Clock
from mssrb.util.constants import CHECK_IN_CLOSE_BUFFER, ROOM_TYPE_NO_SHOW_REFUND_RATE
from mssrb.util.exceptions import NotFoundError, ValidationError
from mssrb.util.money import money


class AdminService:
    """
    Coordinate admin actions over bookings, deposits, and rooms.

    Admin users can manage room records and booking statuses. They cannot manage
    student accounts, passwords, room prices, external payments, or equipment
    inventory quantities.
    """

    def __init__(
        self,
        booking_repository: BookingRepository,
        deposit_repository: DepositRepository,
        room_service: RoomService,
        funds_service: FundsService,
        package_service: PackageService,
        conduct_service: ConductService,
        clock: Clock,
    ) -> None:
        """
        Create an admin service with booking, deposit, room, and conduct services.

        Repositories persist booking/deposit status changes. Injected services
        handle room management, refunds, package restoration, strikes, bans, and
        clock-dependent status rules.
        """
        self.booking_repository = booking_repository
        self.deposit_repository = deposit_repository
        self.room_service = room_service
        self.funds_service = funds_service
        self.package_service = package_service
        self.conduct_service = conduct_service
        self.clock = clock

    def list_bookings(self) -> list[Booking]:
        """
        Return all booking records for admin review.

        The returned list includes historical statuses so admins can review
        current and past booking state.
        """
        return self.booking_repository.list_bookings()

    def list_rooms(self) -> list[Room]:
        """
        Return active rooms for admin room-management views.

        Soft-deleted rooms are excluded by RoomService.
        """
        return self.room_service.list_rooms()

    def sorted_bookings(
        self,
        bookings: list[Booking],
        statuses: set[BookingStatus] | None = None,
    ) -> list[Booking]:
        """
        Return bookings ordered by distance from the current system clock.

        bookings supplies the records to sort, and statuses optionally filters
        by booking status before sorting. The returned list is closest-first.
        """
        if statuses is not None:
            bookings = [booking for booking in bookings if booking.status in statuses]
        now = self.clock.now()
        return sorted(
            bookings,
            key=lambda booking: (
                abs((booking.time_slot.start_datetime - now).total_seconds()),
                booking.time_slot.start_datetime,
                booking.booking_id,
            ),
        )

    def check_in(self, booking_id: str) -> None:
        """
        Mark a confirmed booking as checked in within the allowed time window.

        Check-in is only available after the booking starts and before the final
        15 minutes, when the admin should use no-show handling instead.
        booking_id selects the booking row to update.
        """
        booking = self.booking_repository.find_by_id(booking_id)
        if booking is None:
            raise NotFoundError("Booking not found.")
        if booking.status != BookingStatus.CONFIRMED:
            raise ValidationError("Only confirmed bookings can be checked in.")
        now = self.clock.now()
        if now < booking.time_slot.start_datetime:
            raise ValidationError("Check-in can only occur after the booking start time.")
        if now >= booking.time_slot.end_datetime - CHECK_IN_CLOSE_BUFFER:
            raise ValidationError("Booking is too late to check in; mark it as no-show instead.")
        booking.status = BookingStatus.CHECKED_IN
        booking.check_in_at = now
        self.booking_repository.save_booking(booking)

    def mark_no_show(self, booking_id: str) -> dict[str, object]:
        """
        Mark a confirmed booking as no-show and apply forfeiture rules.

        No-show handling may refund part of room payment/package value and any
        held equipment deposit. It also records one no-show strike because late
        cancellation and no-show strikes share the same ban threshold. booking_id
        selects the booking, and the returned dictionary contains refund,
        deposit, strike, and ban outcomes.
        """
        booking = self.booking_repository.find_by_id(booking_id)
        if booking is None:
            raise NotFoundError("Booking not found.")
        if booking.status != BookingStatus.CONFIRMED:
            raise ValidationError("Only confirmed bookings can be marked as no-show.")
        now = self.clock.now()
        if now < booking.time_slot.end_datetime - CHECK_IN_CLOSE_BUFFER:
            raise ValidationError("No-show can only be recorded in the final 15 minutes of the booking or later.")

        room = self.room_service.get_room(booking.room_id)
        refund_rate = ROOM_TYPE_NO_SHOW_REFUND_RATE[room.room_type]
        cash_refund = money(booking.room_payment_amount * refund_rate)
        package_hours_restore = (booking.package_hours_applied * refund_rate).quantize(Decimal("0.1"))

        # No-show penalties are represented as retained room payment/package
        # value. Equipment deposit is refunded because no equipment is issued.
        if cash_refund > Decimal("0.00"):
            self.funds_service.credit(
                booking.student_account_id,
                cash_refund,
                TransactionType.BOOKING_REFUND,
                booking.booking_id,
                "No-show partial room payment refund",
            )
        if package_hours_restore > Decimal("0.0"):
            self.package_service.restore_hours(booking.student_account_id, package_hours_restore)
            student = self.funds_service.get_student(booking.student_account_id)
            self.funds_service.record_transaction(
                student,
                TransactionType.PACKAGE_HOURS_RESTORED,
                Decimal("0.00"),
                booking.booking_id,
                f"Restored {package_hours_restore} package hours after no-show",
            )

        deposit_refund = self._refund_held_deposit(
            booking,
            "Equipment deposit refunded because no equipment was issued",
        )
        student = self.funds_service.get_student(booking.student_account_id)
        self.funds_service.record_transaction(
            student,
            TransactionType.NO_SHOW_FORFEITURE,
            Decimal("0.00"),
            booking.booking_id,
            f"No-show forfeiture retained AUD {money(booking.room_payment_amount - cash_refund)}",
        )
        strike, ban = self.conduct_service.record_no_show(
            booking.student_account_id,
            booking.booking_id,
            now,
        )
        booking.status = BookingStatus.NO_SHOW
        self.booking_repository.save_booking(booking)
        return {
            "booking": booking,
            "cash_refund": cash_refund,
            "package_hours_restored": package_hours_restore,
            "deposit_refund": deposit_refund,
            "strike": strike,
            "ban": ban,
        }

    def confirm_show(self, booking_id: str) -> dict[str, object]:
        """
        Correct a no-show booking back to confirmed and roll back conduct effects.

        The correction deliberately leaves financial audit rows untouched. Admins
        can correct attendance/status evidence and the related strike/ban, while
        historical refunds and forfeiture transactions remain visible. booking_id
        selects the no-show booking, and removed strike/ban rows are returned.
        """
        booking = self.booking_repository.find_by_id(booking_id)
        if booking is None:
            raise NotFoundError("Booking not found.")
        if booking.status != BookingStatus.NO_SHOW:
            raise ValidationError("Only no-show bookings can be confirmed as show.")
        removed_strikes, removed_bans = self.conduct_service.revert_no_show(
            booking.student_account_id,
            booking.booking_id,
            self.clock.now().date(),
        )
        booking.status = BookingStatus.CONFIRMED
        booking.check_in_at = None
        booking.check_out_at = None
        self.booking_repository.save_booking(booking)
        return {
            "booking": booking,
            "removed_strikes": removed_strikes,
            "removed_bans": removed_bans,
        }

    def check_out(
        self,
        booking_id: str,
        equipment_returned: bool = True,
        damage_amount: Decimal = Decimal("0.00"),
        damage_description: str = "",
    ) -> None:
        """
        Mark a checked-in booking as checked out and settle any equipment deposit.

        Full refund is recorded when equipment is returned without damage.
        Otherwise the deposit may be partially or fully retained for damage or
        non-return evidence. booking_id selects the booking, equipment_returned
        and damage details decide the deposit outcome.
        """
        booking = self.booking_repository.find_by_id(booking_id)
        if booking is None:
            raise NotFoundError("Booking not found.")
        if booking.status != BookingStatus.CHECKED_IN:
            raise ValidationError("Only checked-in bookings can be checked out.")
        booking.status = BookingStatus.CHECKED_OUT
        booking.check_out_at = self.clock.now()
        self.booking_repository.save_booking(booking)

        if booking.equipment_requested and booking.deposit_id:
            deposit = self.deposit_repository.find_by_id(booking.deposit_id)
            if deposit is None:
                raise NotFoundError("Deposit record not found.")
            damage_amount = money(damage_amount)
            if equipment_returned and damage_amount <= Decimal("0.00"):
                deposit.status = DepositStatus.REFUNDED
                deposit.refunded_at = self.clock.now()
                self.deposit_repository.save_deposit(deposit)
                self.funds_service.credit(
                    booking.student_account_id,
                    deposit.amount,
                    TransactionType.EQUIPMENT_DEPOSIT_REFUND,
                    deposit.deposit_id,
                    "Equipment returned without damage",
                )
            else:
                # Retained deposit is capped at the original hold so admin input
                # cannot create a negative refund or over-deduct from the student.
                retained = min(
                    damage_amount if damage_amount > Decimal("0.00") else deposit.amount,
                    deposit.amount,
                )
                refund = money(deposit.amount - retained)
                deposit.damage_deducted = retained
                deposit.damage_description = damage_description or "Equipment not returned or damaged"
                deposit.refunded_at = self.clock.now()
                deposit.status = (
                    DepositStatus.FULLY_DEDUCTED
                    if refund == Decimal("0.00")
                    else DepositStatus.PARTIALLY_DEDUCTED
                )
                self.deposit_repository.save_deposit(deposit)
                student = self.funds_service.get_student(booking.student_account_id)
                self.funds_service.record_transaction(
                    student,
                    TransactionType.EQUIPMENT_DAMAGE_DEDUCTION,
                    retained,
                    deposit.deposit_id,
                    deposit.damage_description,
                )
                if refund > Decimal("0.00"):
                    self.funds_service.credit(
                        booking.student_account_id,
                        refund,
                        TransactionType.EQUIPMENT_DEPOSIT_REFUND,
                        deposit.deposit_id,
                        "Partial equipment deposit refund",
                    )

    def _refund_held_deposit(self, booking: Booking, description: str) -> Decimal:
        """
        Refund a held equipment deposit when no equipment settlement is needed.

        booking supplies the deposit ID and student account. description is used
        on the refund transaction. The refunded amount is returned.
        """
        if not booking.deposit_id:
            return Decimal("0.00")
        deposit = self.deposit_repository.find_by_id(booking.deposit_id)
        if deposit is None or deposit.status != DepositStatus.HELD:
            return Decimal("0.00")
        deposit.status = DepositStatus.REFUNDED
        deposit.refunded_at = self.clock.now()
        self.deposit_repository.save_deposit(deposit)
        self.funds_service.credit(
            booking.student_account_id,
            deposit.amount,
            TransactionType.EQUIPMENT_DEPOSIT_REFUND,
            deposit.deposit_id,
            description,
        )
        return deposit.amount

    def create_room(
        self,
        room_name: str,
        building: str,
        location: str,
        room_type: RoomType,
        capacity: int,
        characteristics: str,
        opening_hours: list[OpeningHours],
    ) -> Room:
        """
        Delegate room creation to RoomService.

        The room fields and opening_hours are validated and persisted by
        RoomService. The created Room is returned.
        """
        return self.room_service.create_room(
            room_name,
            building,
            location,
            room_type,
            capacity,
            characteristics,
            opening_hours,
        )

    def update_standard_equipment(self, room_id: str, standard_equipment: str) -> Room:
        """
        Delegate standard-equipment description updates to RoomService.

        room_id selects the room and standard_equipment is the new description.
        The updated Room is returned.
        """
        return self.room_service.update_standard_equipment(room_id, standard_equipment)

    def update_opening_hours(self, room_id: str, opening_hours: list[OpeningHours]) -> None:
        """
        Delegate opening-hours updates to RoomService.

        room_id selects the room, and opening_hours supplies the replacement
        weekly schedule. RoomService persists the change when it is valid.
        """
        self.room_service.update_opening_hours(room_id, opening_hours)

    def delete_room(self, room_id: str) -> None:
        """
        Delegate room soft deletion to RoomService.

        room_id selects the room to mark inactive after RoomService checks for
        active or future bookings.
        """
        self.room_service.delete_room(room_id)

    def update_room_price(self, room_id: str, hourly_rate: Decimal) -> None:
        """
        Delegate unsupported price editing rejection to RoomService.

        room_id and hourly_rate are accepted only to produce the service-layer
        unsupported-feature error.
        """
        self.room_service.update_room_price(room_id, hourly_rate)

    def manage_equipment_quantity(self, room_id: str, quantity: int) -> None:
        """
        Delegate unsupported equipment-quantity rejection to RoomService.

        room_id and quantity are accepted only to produce the service-layer
        unsupported-feature error.
        """
        self.room_service.manage_equipment_quantity(room_id, quantity)
