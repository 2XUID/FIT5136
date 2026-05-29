"""
Expose room catalogue and search use cases to boundary code.

RoomController adapts optional terminal search fields into the TimeSlot object
expected by RoomService.
"""

from datetime import date, time
from decimal import Decimal

from mssrb.entity.enums import RoomType
from mssrb.entity.opening_hours import OpeningHours
from mssrb.entity.room import Room
from mssrb.entity.time_slot import TimeSlot
from mssrb.service.room_service import RoomService


class RoomController:
    """
    Coordinate room listing, details, and filtered search requests.

    The controller adapts boundary search fields and delegates availability
    calculation to RoomService.
    """

    def __init__(self, room_service: RoomService) -> None:
        """
        Create a room controller with its service dependency.

        room_service handles room catalogue access, details, and calculated
        availability filtering.
        """
        self.room_service = room_service

    def list_rooms(self) -> list[Room]:
        """
        Return active rooms.

        The returned list comes from RoomService and excludes inactive rooms.
        """
        return self.room_service.list_rooms()

    def room_details(self, room_id: str) -> tuple[Room, list[OpeningHours]]:
        """
        Return a room and its saved opening-hours rows.

        room_id selects the active room. The returned tuple contains the Room
        and its weekly opening-hour rows.
        """
        return self.room_service.room_details(room_id)

    def search_rooms(
        self,
        building: str = "",
        location: str = "",
        room_type: RoomType | None = None,
        capacity: int | None = None,
        booking_date: date | None = None,
        start_time: time | None = None,
        duration_hours: Decimal | None = None,
        student_account_id: str | None = None,
    ) -> list[Room]:
        """
        Search rooms and optionally include calculated availability filtering.

        Empty catalogue filters are ignored. booking_date, start_time, and
        duration_hours are combined into a TimeSlot only when all three are
        supplied. The returned list contains matching active Room entities.
        """
        slot = None
        # Availability filtering only runs when the boundary supplied a complete
        # date, start time, and duration. Partial filters stay catalogue-only.
        if booking_date and start_time and duration_hours:
            slot = TimeSlot(booking_date, start_time, duration_hours)
        return self.room_service.search_rooms(
            building,
            location,
            room_type,
            capacity,
            slot,
            student_account_id,
        )
