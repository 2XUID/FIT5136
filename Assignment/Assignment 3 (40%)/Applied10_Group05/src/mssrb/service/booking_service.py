"""
Coordinate MSSRB booking checkout and confirmation workflows.

The service layer keeps business rules out of the terminal boundary. It checks
student eligibility, booking windows, room availability, package use, promo use,
funds, deposits, and final booking persistence.
"""

from datetime import date, timedelta
from decimal import Decimal

from mssrb.entity.booking import Booking
from mssrb.entity.deposit import Deposit
from mssrb.entity.enums import BookingStatus, DepositStatus, RoomType, TransactionType
from mssrb.entity.package import PackageUsage
from mssrb.entity.promo import PromoCodeRedemption
from mssrb.entity.student import Student
from mssrb.entity.time_slot import TimeSlot
from mssrb.repository.booking_repository import BookingRepository
from mssrb.repository.deposit_repository import DepositRepository
from mssrb.repository.promo_repository import PromoRepository
from mssrb.service.checkout_service import CheckoutQuote, CheckoutService
from mssrb.service.conduct_service import ConductService
from mssrb.service.funds_service import FundsService
from mssrb.service.package_service import PackageService
from mssrb.service.room_service import RoomService
from mssrb.util.clock import Clock
from mssrb.util.constants import (
    ACTIVE_BOOKING_STATUSES,
    ACTIVE_FUTURE_BOOKING_LIMIT,
    BOOKING_WINDOW_DAYS,
    EQUIPMENT_DEPOSIT,
    PROMO_CODE_NEWBIE20,
)
from mssrb.util.exceptions import InsufficientFundsError, ValidationError
from mssrb.util.money import money
from mssrb.validator.booking_validator import BookingValidator


class BookingService:
    """
    Orchestrate booking validation, checkout preparation, and booking creation.

    No booking record, balance deduction, package-hour deduction, promo
    redemption, or deposit hold should occur until confirmation succeeds.
    """

    def __init__(
        self,
        booking_repository: BookingRepository,
        deposit_repository: DepositRepository,
        promo_repository: PromoRepository,
        conduct_service: ConductService,
        room_service: RoomService,
        funds_service: FundsService,
        package_service: PackageService,
        checkout_service: CheckoutService,
        clock: Clock,
    ) -> None:
        """
        Create a booking service with repositories and collaborating services.

        The repositories persist bookings, deposits, and promo redemptions.
        Injected services enforce conduct, room availability, funds, package,
        checkout, and clock-dependent rules.
        """
        self.booking_repository = booking_repository
        self.deposit_repository = deposit_repository
        self.promo_repository = promo_repository
        self.conduct_service = conduct_service
        self.room_service = room_service
        self.funds_service = funds_service
        self.package_service = package_service
        self.checkout_service = checkout_service
        self.clock = clock

    def validate_booking_date(self, booking_date: date) -> None:
        """
        Validate date-only booking limits before collecting time details.

        booking_date must not be in the past or more than three weeks ahead of
        the injected clock date. ValidationError is raised when invalid.
        """
        now = self.clock.now()
        if booking_date < now.date():
            raise ValidationError("Booking must be in the future.")
        if booking_date > (now.date() + timedelta(days=BOOKING_WINDOW_DAYS)):
            raise ValidationError("Booking must be no more than 3 weeks in advance.")

    def validate_booking_duration(self, duration_hours: Decimal, room_type: RoomType) -> None:
        """
        Validate duration increments and room-type minimum duration.

        duration_hours is the requested booking length, and room_type selects
        the minimum-duration rule. ValidationError is raised when invalid.
        """
        BookingValidator.validate_duration(duration_hours, room_type)

    def validate_booking_window(self, slot: TimeSlot, room_type: RoomType) -> None:
        """
        Validate booking date/time window and room-type advance rules.

        slot supplies the requested start datetime, and room_type selects the
        advance-notice rule. ValidationError is raised when invalid.
        """
        BookingValidator.validate_booking_window(slot, room_type, self.clock.now())

    def prepare_checkout(
        self,
        student_account_id: str,
        room_id: str,
        slot: TimeSlot,
        use_package: bool = False,
        promo_code: str = "",
        equipment_requested: bool = False,
    ) -> CheckoutQuote:
        """
        Build a checkout quote for a student booking request without mutation.

        The method validates booking eligibility and affordability but does not
        create CSV records or change balances. This supports the terminal review
        screen where the student can still cancel checkout safely.
        student_account_id, room_id, slot, package choice, promo code, and
        equipment choice define the returned CheckoutQuote.
        """
        student = self.funds_service.get_student(student_account_id)
        room = self.room_service.get_room(room_id)
        # Validate the static time rules before any entitlement, promo, or funds
        # calculations so invalid requests do not produce misleading quotes.
        self.validate_booking_duration(slot.duration_hours, room.room_type)
        self.validate_booking_window(slot, room.room_type)
        self._validate_booking_eligibility(student)
        # Availability is calculated from opening hours and persisted bookings,
        # not from a manually maintained room status field.
        self.room_service.validate_available(room_id, slot, student_account_id)

        normalized_promo = promo_code.strip().upper()
        if normalized_promo and normalized_promo != PROMO_CODE_NEWBIE20:
            raise ValidationError("Unsupported promo code.")
        if use_package and room.room_type != RoomType.SMALL:
            # Package hours are an entitlement for small rooms only and cannot
            # subsidise medium or large rooms.
            raise ValidationError("Package hours can only be used for small room bookings.")

        available_package_hours = self.package_service.available_hours(student.account_id)
        planned_package_hours = Decimal("0.0")
        package_usages: tuple[PackageUsage, ...] = ()
        if use_package and room.room_type == RoomType.SMALL:
            planned_package_hours = min(slot.duration_hours, available_package_hours)
            package_usages = self.package_service.plan_usage(
                student.account_id,
                planned_package_hours,
                room.room_type,
            )
        if normalized_promo == PROMO_CODE_NEWBIE20 and planned_package_hours > Decimal("0.0"):
            raise ValidationError("NEWBIE20 cannot be used with package hours.")

        promo_eligible = self._is_promo_eligible(student.account_id, room.room_type, normalized_promo)
        if normalized_promo == PROMO_CODE_NEWBIE20 and not promo_eligible:
            raise ValidationError("NEWBIE20 is only available for the first eligible small-room booking.")

        quote = self.checkout_service.calculate_quote(
            student.account_id,
            room,
            slot.duration_hours,
            available_package_hours,
            use_package,
            normalized_promo,
            promo_eligible,
            equipment_requested,
            package_usages,
        )
        if student.balance < quote.total_due:
            raise InsufficientFundsError("Insufficient internal balance for checkout.")
        return quote

    def confirm_booking(
        self,
        student_account_id: str,
        room_id: str,
        slot: TimeSlot,
        use_package: bool = False,
        promo_code: str = "",
        equipment_requested: bool = False,
    ) -> Booking:
        """
        Create a confirmed booking after the final checkout validation passes.

        Confirmation repeats checkout preparation so the room slot is checked
        again immediately before any balance, package, deposit, promo, or booking
        CSV writes occur. The request parameters match prepare_checkout, and the
        saved Booking is returned after related state changes are committed.
        """
        # Calling prepare_checkout here is the final availability and funds
        # recheck. It protects against another booking being confirmed after the
        # student first viewed the review screen.
        quote = self.prepare_checkout(
            student_account_id,
            room_id,
            slot,
            use_package=use_package,
            promo_code=promo_code,
            equipment_requested=equipment_requested,
        )
        booking_id = BookingRepository.new_booking_id()
        deposit_id = ""
        if quote.package_hours_applied > Decimal("0.0"):
            # Package entitlement is consumed before the booking is saved so the
            # final booking record reflects the committed payment mix. The
            # ``quote.package_usages`` already encodes the oldest-first plan from
            # prepare_checkout, so consumption is a single write step.
            self.package_service.apply_usages(student_account_id, quote.package_usages)
            student = self.funds_service.get_student(student_account_id)
            details = "; ".join(
                f"{usage.hours_applied}h from {usage.package_id}" for usage in quote.package_usages
            )
            self.funds_service.record_transaction(
                student,
                TransactionType.PACKAGE_HOURS_USED,
                Decimal("0.00"),
                booking_id,
                f"Applied package hours: {details}",
            )
        if quote.final_room_payment > Decimal("0.00"):
            self.funds_service.debit(
                student_account_id,
                quote.final_room_payment,
                TransactionType.BOOKING_PAYMENT,
                booking_id,
                "Room booking payment",
            )
        if quote.equipment_requested:
            # The equipment deposit is independent from room charge discounts and
            # package benefits, so the full AUD 100 hold is recorded when needed.
            deposit_id = DepositRepository.new_deposit_id()
            self.funds_service.debit(
                student_account_id,
                EQUIPMENT_DEPOSIT,
                TransactionType.EQUIPMENT_DEPOSIT_HOLD,
                deposit_id,
                "Additional equipment deposit hold",
            )
            deposit = Deposit(
                deposit_id=deposit_id,
                booking_id=booking_id,
                student_account_id=student_account_id,
                amount=money(EQUIPMENT_DEPOSIT),
                status=DepositStatus.HELD,
                held_at=self.clock.now(),
            )
            self.deposit_repository.save_deposit(deposit)

        booking = Booking(
            booking_id=booking_id,
            student_account_id=student_account_id,
            room_id=room_id,
            time_slot=slot,
            status=BookingStatus.CONFIRMED,
            room_charge=quote.room_charge,
            room_payment_amount=quote.final_room_payment,
            package_hours_applied=quote.package_hours_applied,
            promo_code=quote.promo_code if quote.promo_discount > Decimal("0.00") else "",
            promo_discount=quote.promo_discount,
            equipment_requested=quote.equipment_requested,
            deposit_id=deposit_id,
            created_at=self.clock.now(),
        )
        self.booking_repository.save_booking(booking)
        if quote.promo_discount > Decimal("0.00"):
            # Promo redemption is recorded after booking creation because the
            # redemption evidence references the final booking ID.
            redemption = PromoCodeRedemption(
                redemption_id=PromoRepository.new_redemption_id(),
                student_account_id=student_account_id,
                booking_id=booking.booking_id,
                promo_code=quote.promo_code,
                discount_amount=quote.promo_discount,
                redeemed_at=self.clock.now(),
            )
            self.promo_repository.add_redemption(redemption)
            student = self.funds_service.get_student(student_account_id)
            self.funds_service.record_transaction(
                student,
                TransactionType.PROMO_DISCOUNT,
                Decimal("0.00"),
                booking.booking_id,
                f"Applied {quote.promo_code} discount AUD {quote.promo_discount}",
            )
        return booking

    def list_student_bookings(self, student_account_id: str) -> list[Booking]:
        """
        Return all bookings for one student account, including history.

        student_account_id is matched against persisted booking rows. The
        returned list includes confirmed, cancelled, checked-in, checked-out,
        and no-show bookings.
        """
        return [
            booking
            for booking in self.booking_repository.list_bookings()
            if booking.student_account_id == student_account_id
        ]

    def _validate_booking_eligibility(self, student: Student) -> None:
        """
        Reject bookings for banned students or students at the active future limit.

        The booking limit counts confirmed and checked-in future bookings only,
        so cancelled, no-show, checked-out, and past bookings remain historical.
        """
        now = self.clock.now()
        self.conduct_service.validate_booking_allowed(student.account_id, now.date())
        active_future = [
            booking
            for booking in self.booking_repository.list_bookings()
            if booking.student_account_id == student.account_id
            and booking.status in ACTIVE_BOOKING_STATUSES
            and booking.time_slot.start_datetime > now
        ]
        if len(active_future) >= ACTIVE_FUTURE_BOOKING_LIMIT:
            raise ValidationError(
                f"Student already has {ACTIVE_FUTURE_BOOKING_LIMIT} active future bookings."
            )

    def _is_promo_eligible(self, student_account_id: str, room_type: RoomType, promo_code: str) -> bool:
        """
        Return whether NEWBIE20 can be applied to this checkout.

        The promo is first-use only, applies to small rooms only, is not
        combinable with package-hour payment, and is rejected once a student has
        any previous booking or recorded redemption.
        """
        normalized = promo_code.strip().upper()
        if not normalized:
            return False
        if normalized != PROMO_CODE_NEWBIE20 or room_type != RoomType.SMALL:
            return False
        if self.promo_repository.list_for_student(student_account_id):
            return False
        # The first-use rule checks both recorded redemptions and existing
        # bookings so a student cannot apply NEWBIE20 after a previous booking
        # that did not use the promo code.
        if self.booking_repository.list_bookings():
            return not any(
                booking.student_account_id == student_account_id
                for booking in self.booking_repository.list_bookings()
            )
        return True
