"""
Expose booking and cancellation use cases to boundary code.

The controller keeps terminal menus independent from BookingService and
CancellationService construction details.
"""

from datetime import date
from decimal import Decimal

from mssrb.entity.booking import Booking
from mssrb.entity.enums import RoomType
from mssrb.entity.time_slot import TimeSlot
from mssrb.service.booking_service import BookingService
from mssrb.service.cancellation_service import CancellationService
from mssrb.service.checkout_service import CheckoutQuote


class BookingController:
    """
    Coordinate checkout, booking confirmation, listing, and cancellation requests.

    The controller delegates booking rules to BookingService and cancellation
    rules to CancellationService.
    """

    def __init__(
        self,
        booking_service: BookingService,
        cancellation_service: CancellationService,
    ) -> None:
        """
        Create a booking controller with booking and cancellation services.

        booking_service handles checkout and confirmation. cancellation_service
        handles cancellation preview and commit workflows.
        """
        self.booking_service = booking_service
        self.cancellation_service = cancellation_service

    def prepare_checkout(
        self,
        student_account_id: str,
        room_id: str,
        slot: TimeSlot,
        use_package: bool,
        promo_code: str,
        equipment_requested: bool,
    ) -> CheckoutQuote:
        """
        Return a non-mutating checkout quote for the terminal review screen.

        student_account_id, room_id, slot, package choice, promo code, and
        equipment choice are forwarded to BookingService. The CheckoutQuote is
        returned for display.
        """
        # Keep checkout preview separate from confirmation so the boundary can
        # show a review screen without creating bookings or changing balances.
        return self.booking_service.prepare_checkout(
            student_account_id,
            room_id,
            slot,
            use_package=use_package,
            promo_code=promo_code,
            equipment_requested=equipment_requested,
        )

    def confirm_booking(
        self,
        student_account_id: str,
        room_id: str,
        slot: TimeSlot,
        use_package: bool,
        promo_code: str,
        equipment_requested: bool,
    ) -> Booking:
        """
        Confirm a booking and trigger the service-layer side effects.

        The parameters match prepare_checkout. The saved Booking is returned
        after BookingService applies payment, entitlement, promo, and deposit
        effects.
        """
        # Confirmation stays on a separate path so BookingService can repeat
        # final availability and funds checks immediately before CSV writes.
        return self.booking_service.confirm_booking(
            student_account_id,
            room_id,
            slot,
            use_package=use_package,
            promo_code=promo_code,
            equipment_requested=equipment_requested,
        )

    def list_student_bookings(self, student_account_id: str) -> list[Booking]:
        """
        Return all bookings for a student.

        student_account_id selects the student's booking history, including past
        and current statuses.
        """
        return self.booking_service.list_student_bookings(student_account_id)

    def list_cancellable_bookings(self, student_account_id: str) -> list[Booking]:
        """
        Return bookings currently eligible for student cancellation.

        student_account_id selects the future confirmed bookings returned from
        CancellationService.
        """
        return self.cancellation_service.list_cancellable_bookings(student_account_id)

    def validate_booking_date(self, booking_date: date) -> None:
        """
        Validate date-only booking limits without exposing service internals.

        booking_date is passed to BookingService, which raises ValidationError
        when it is outside the allowed window.
        """
        self.booking_service.validate_booking_date(booking_date)

    def validate_booking_duration(self, duration_hours: Decimal, room_type: RoomType) -> None:
        """
        Validate booking duration rules without exposing service internals.

        duration_hours and room_type are passed to BookingService for increment
        and minimum-duration checks.
        """
        self.booking_service.validate_booking_duration(duration_hours, room_type)

    def validate_booking_window(self, slot: TimeSlot, room_type: RoomType) -> None:
        """
        Validate date/time booking-window rules without exposing service internals.

        slot and room_type are passed to BookingService for future-date,
        three-week, and advance-notice checks.
        """
        self.booking_service.validate_booking_window(slot, room_type)

    def cancel_booking(self, student_account_id: str, booking_id: str) -> dict[str, object]:
        """
        Cancel a student's booking through CancellationService.

        student_account_id and booking_id identify the booking. The returned
        dictionary contains refund, deposit, strike, and ban outcomes.
        """
        return self.cancellation_service.cancel_booking(student_account_id, booking_id)

    def preview_cancellation(self, student_account_id: str, booking_id: str) -> dict[str, object]:
        """
        Return cancellation consequences without mutating persisted records.

        student_account_id and booking_id identify the booking. The returned
        dictionary is used by the boundary confirmation screen.
        """
        return self.cancellation_service.preview_cancellation(student_account_id, booking_id)
