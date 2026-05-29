"""
Provide booking validation rules for the MSSRB service layer.

The validator enforces time and duration constraints before services create
checkout quotes, mutate balances, or persist booking records.
"""

from datetime import datetime
from decimal import Decimal

from mssrb.entity.enums import RoomType
from mssrb.entity.time_slot import TimeSlot
from mssrb.util.constants import (
    BOOKING_DURATION_INCREMENT_HOURS,
    BOOKING_WINDOW_DAYS,
    HOURS_PER_DAY,
    ROOM_TYPE_ADVANCE_HOURS,
    ROOM_TYPE_MIN_DURATION_HOURS,
    SECONDS_PER_HOUR,
)
from mssrb.util.exceptions import ValidationError


class BookingValidator:
    """
    Validate booking time-slot constraints from the requirement baseline.

    Conflict, duplicate, active-booking-limit, and ban checks need repositories,
    so those rules stay in BookingService and RoomService.
    """

    @staticmethod
    def validate_duration(duration_hours: Decimal, room_type: RoomType) -> None:
        """
        Validate positive duration, half-hour increments, and room minimums.

        duration_hours is the requested booking length, and room_type selects
        the minimum duration rule. ValidationError is raised when any rule
        fails.
        """
        if duration_hours <= Decimal("0.0"):
            raise ValidationError("Booking duration must be positive.")
        steps = duration_hours / BOOKING_DURATION_INCREMENT_HOURS
        if steps != steps.to_integral_value():
            raise ValidationError(
                f"Booking duration must use {BOOKING_DURATION_INCREMENT_HOURS}-hour increments."
            )
        minimum = ROOM_TYPE_MIN_DURATION_HOURS[room_type]
        if duration_hours < minimum:
            raise ValidationError(f"{room_type.value.title()} room minimum duration is {minimum} hours.")

    @staticmethod
    def validate_booking_window(slot: TimeSlot, room_type: RoomType, now: datetime) -> None:
        """
        Validate future dating, three-week maximum, and advance notice.

        slot supplies the requested start date and time, room_type selects the
        advance-notice rule, and now is the comparison clock. ValidationError is
        raised when the slot is outside the allowed booking window.
        """
        if slot.start_datetime <= now:
            raise ValidationError("Booking must be in the future.")
        seconds_until_start = (slot.start_datetime - now).total_seconds()
        if seconds_until_start > BOOKING_WINDOW_DAYS * HOURS_PER_DAY * SECONDS_PER_HOUR:
            raise ValidationError("Booking must be no more than 3 weeks in advance.")
        hours_until_start = Decimal(str(seconds_until_start / SECONDS_PER_HOUR))
        required_hours = ROOM_TYPE_ADVANCE_HOURS[room_type]
        if hours_until_start < required_hours:
            raise ValidationError(
                f"{room_type.value.title()} room must be booked at least {required_hours} hours before start time."
            )
