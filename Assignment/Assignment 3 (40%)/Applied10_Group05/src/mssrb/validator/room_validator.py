"""
Provide room validation rules for MSSRB room management.

The validator enforces static room constraints. Rules that require existing
bookings, such as deletion and opening-hour conflict checks, remain in the room
service where repositories are available.
"""

from mssrb.entity.enums import RoomType
from mssrb.util.constants import ROOM_TYPE_CAPACITY
from mssrb.util.exceptions import ValidationError


class RoomValidator:
    """Validate room catalogue fields before CSV persistence."""

    @staticmethod
    def validate_capacity(room_type: RoomType, capacity: int) -> None:
        """
        Validate that capacity fits the confirmed range for a room type.

        room_type selects the confirmed capacity range, and capacity is the
        submitted room capacity. ValidationError is raised when it is outside
        the range.
        """
        low, high = ROOM_TYPE_CAPACITY[room_type]
        if capacity < low or capacity > high:
            raise ValidationError(f"{room_type.value.title()} room capacity must be between {low} and {high}.")

    @staticmethod
    def validate_opening_times(open_time, close_time) -> None:
        """
        Validate that an opening interval has a positive duration.

        open_time and close_time must form a positive interval. ValidationError
        is raised for zero-length, reversed, or overnight ranges.
        """
        if open_time >= close_time:
            raise ValidationError(
                "Opening time must be before closing time on the same day. "
                "Overnight or 24-hour room hours are outside the confirmed scope."
            )
