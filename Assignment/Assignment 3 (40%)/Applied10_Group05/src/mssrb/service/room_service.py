"""
Manage room catalogue, opening hours, and calculated availability.

RoomService enforces room business rules while repositories remain responsible
only for CSV persistence. Availability is derived from opening hours and active
bookings instead of a manually editable availability flag.
"""

from datetime import time

from mssrb.entity.booking import Booking
from mssrb.entity.enums import BookingStatus, RoomType
from mssrb.entity.opening_hours import OpeningHours
from mssrb.entity.room import Room
from mssrb.entity.time_slot import TimeSlot
from mssrb.repository.booking_repository import BookingRepository
from mssrb.repository.room_repository import RoomRepository
from mssrb.util.clock import Clock
from mssrb.util.constants import ACTIVE_BOOKING_STATUSES, DAYS_PER_WEEK, ROOM_TYPE_STANDARD_EQUIPMENT
from mssrb.util.exceptions import ConflictError, NotFoundError, UnsupportedFeatureError, ValidationError
from mssrb.validator.room_validator import RoomValidator


class RoomService:
    """
    Coordinate room creation, search, updates, deletion, and availability checks.

    Admin users can update standard equipment descriptions and opening hours,
    but they cannot edit fixed room prices or manage equipment inventory
    quantities.
    """

    def __init__(self, room_repository: RoomRepository, booking_repository: BookingRepository, clock: Clock) -> None:
        """
        Create a room service with room and booking storage.

        room_repository persists catalogue/opening-hour changes,
        booking_repository supplies conflicts, and clock is used for active or
        future booking checks.
        """
        self.room_repository = room_repository
        self.booking_repository = booking_repository
        self.clock = clock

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
        Create an active room with fixed type-based equipment and pricing.

        Opening hours are validated before the room and hours are written to CSV
        so invalid room definitions do not leave partial catalogue records. The
        room fields and opening_hours are used to create and return the saved
        Room.
        """
        RoomValidator.validate_capacity(room_type, capacity)
        for hours in opening_hours:
            RoomValidator.validate_opening_times(hours.open_time, hours.close_time)
        room = Room(
            room_id=RoomRepository.new_room_id(),
            room_name=room_name.strip(),
            building=building.strip(),
            location=location.strip(),
            room_type=room_type,
            capacity=capacity,
            standard_equipment=ROOM_TYPE_STANDARD_EQUIPMENT[room_type],
            characteristics=characteristics.strip(),
            active=True,
        )
        self.room_repository.save_room(room)
        fixed_hours = [
            OpeningHours(room.room_id, hours.weekday, hours.open_time, hours.close_time)
            for hours in opening_hours
        ]
        self.room_repository.replace_opening_hours(room.room_id, fixed_hours)
        return room

    def list_rooms(self) -> list[Room]:
        """
        Return active rooms visible to students and admins.

        The returned list excludes soft-deleted rooms.
        """
        return self.room_repository.list_rooms()

    def get_room(self, room_id: str) -> Room:
        """
        Return an active room or raise NotFoundError for inactive/missing rooms.

        room_id is matched through the repository. The returned Room is always
        active.
        """
        room = self.room_repository.find_by_id(room_id)
        if room is None or not room.active:
            raise NotFoundError("Room not found.")
        return room

    def room_details(self, room_id: str) -> tuple[Room, list[OpeningHours]]:
        """
        Return an active room and its opening hours through the service boundary.

        room_id selects the room and related weekly opening-hour rows.
        """
        room = self.get_room(room_id)
        return room, self.room_repository.list_opening_hours(room.room_id)

    def search_rooms(
        self,
        building: str = "",
        location: str = "",
        room_type: RoomType | None = None,
        capacity: int | None = None,
        slot: TimeSlot | None = None,
        student_account_id: str | None = None,
    ) -> list[Room]:
        """
        Search rooms by catalogue fields and optional calculated availability.

        When a time slot is provided, each candidate room is tested against
        opening hours, room conflicts, and optional student overlap conflicts.
        Empty filters are ignored, and the returned list contains matching
        active Room entities.
        """
        return [
            room
            for room in self.room_repository.list_rooms()
            if self._matches_catalogue_filters(room, building, location, room_type, capacity)
            and self._matches_availability_filter(room, slot, student_account_id)
        ]

    @staticmethod
    def _matches_catalogue_filters(
        room: Room,
        building: str,
        location: str,
        room_type: RoomType | None,
        capacity: int | None,
    ) -> bool:
        """Return True when a room satisfies non-time catalogue filters."""
        return all(
            (
                not building or building.lower() in room.building.lower(),
                not location or location.lower() in room.location.lower(),
                room_type is None or room.room_type == room_type,
                capacity is None or room.capacity >= capacity,
            )
        )

    def _matches_availability_filter(
        self,
        room: Room,
        slot: TimeSlot | None,
        student_account_id: str | None,
    ) -> bool:
        """Return True when no slot was requested or the room is available."""
        if slot is None:
            return True
        # Availability is computed at request time so CSV data cannot drift from
        # a manually stored "available" status.
        return self.is_available(room.room_id, slot, student_account_id=student_account_id)

    def is_available(self, room_id: str, slot: TimeSlot, student_account_id: str | None = None) -> bool:
        """
        Return True when validate_available accepts the requested slot.

        room_id and slot describe the requested booking. student_account_id is
        optional and adds duplicate/overlap checks for that student.
        """
        try:
            self.validate_available(room_id, slot, student_account_id)
            return True
        except (ConflictError, ValidationError, NotFoundError):
            return False

    def validate_available(self, room_id: str, slot: TimeSlot, student_account_id: str | None = None) -> None:
        """
        Validate opening hours, room conflicts, student overlaps, and duplicates.

        Only confirmed and checked-in bookings block a slot. Cancelled,
        checked-out, and no-show records remain historical and do not block new
        availability. room_id and slot describe the request, and
        student_account_id adds student-level overlap checks when provided.
        """
        room = self.get_room(room_id)
        if not self._within_opening_hours(room.room_id, slot):
            raise ValidationError("Requested slot is outside room opening hours.")
        for booking in self._active_bookings():
            self._validate_booking_conflict(booking, room_id, slot, student_account_id)

    def _active_bookings(self) -> list[Booking]:
        """Return bookings that still block rooms or student availability."""
        return [
            booking
            for booking in self.booking_repository.list_bookings()
            if booking.status in ACTIVE_BOOKING_STATUSES
        ]

    def _validate_booking_conflict(
        self,
        booking: Booking,
        room_id: str,
        slot: TimeSlot,
        student_account_id: str | None,
    ) -> None:
        """Raise the same conflict errors used by validate_available."""
        if self._is_duplicate_student_booking(booking, room_id, slot, student_account_id):
            raise ConflictError("Duplicate booking is not allowed.")
        if booking.room_id == room_id and booking.time_slot.overlaps(slot):
            raise ConflictError("Requested slot conflicts with an active/future room booking.")
        if self._is_student_overlap(booking, slot, student_account_id):
            raise ConflictError("Student already has an overlapping booking.")

    @staticmethod
    def _is_duplicate_student_booking(
        booking: Booking,
        room_id: str,
        slot: TimeSlot,
        student_account_id: str | None,
    ) -> bool:
        """Return True for the same student, room, and exact slot."""
        return (
            student_account_id is not None
            and booking.student_account_id == student_account_id
            and booking.room_id == room_id
            and booking.time_slot == slot
        )

    @staticmethod
    def _is_student_overlap(
        booking: Booking,
        slot: TimeSlot,
        student_account_id: str | None,
    ) -> bool:
        """Return True when the same student already has an overlapping slot."""
        return (
            student_account_id is not None
            and booking.student_account_id == student_account_id
            and booking.time_slot.overlaps(slot)
        )

    def update_standard_equipment(self, room_id: str, standard_equipment: str) -> Room:
        """
        Update the standard equipment description for a room.

        This is a text description only; equipment quantity/inventory management
        is intentionally unsupported. room_id selects the room, and the updated
        Room is returned after persistence.
        """
        room = self.get_room(room_id)
        room.standard_equipment = standard_equipment.strip()
        self.room_repository.save_room(room)
        return room

    def update_opening_hours(self, room_id: str, opening_hours: list[OpeningHours]) -> None:
        """
        Replace room opening hours after checking active/future booking conflicts.

        The update is blocked when an existing active/future booking would fall
        outside the proposed hours. room_id selects the room, and opening_hours
        supplies the replacement weekly schedule.
        """
        room = self.get_room(room_id)
        for hours in opening_hours:
            RoomValidator.validate_opening_times(hours.open_time, hours.close_time)
        now = self.clock.now()
        for booking in self.booking_repository.list_bookings():
            if booking.room_id != room.room_id or not self._blocks_room_change(booking, now):
                continue
            if not self._slot_within_hours(booking.time_slot, opening_hours):
                raise ConflictError("Opening-hours update conflicts with active/future bookings.")
        self.room_repository.replace_opening_hours(room.room_id, opening_hours)

    def delete_room(self, room_id: str) -> None:
        """
        Soft-delete a room when no active or future bookings depend on it.

        Rooms are marked inactive instead of removing CSV rows so historical
        bookings can still reference their original room IDs. room_id selects
        the room to mark inactive.
        """
        room = self.get_room(room_id)
        now = self.clock.now()
        for booking in self.booking_repository.list_bookings():
            if booking.room_id == room_id and self._blocks_room_change(booking, now):
                raise ConflictError("Room cannot be deleted while active/future bookings exist.")
        room.active = False
        self.room_repository.save_room(room)

    def update_room_price(self, *_args, **_kwargs) -> None:
        """
        Reject admin price editing because room prices are fixed by type.

        Positional and keyword arguments are accepted only so callers receive a
        clear UnsupportedFeatureError instead of a Python signature error.
        """
        raise UnsupportedFeatureError("Room prices are fixed by room type and cannot be edited.")

    def manage_equipment_quantity(self, *_args, **_kwargs) -> None:
        """
        Reject equipment inventory quantity management as out of scope.

        Positional and keyword arguments are accepted only so callers receive a
        clear UnsupportedFeatureError instead of a Python signature error.
        """
        raise UnsupportedFeatureError("Additional equipment bundle quantity management is out of scope.")

    def _within_opening_hours(self, room_id: str, slot: TimeSlot) -> bool:
        """
        Return whether a slot is fully contained by the room's saved hours.

        room_id selects the opening-hour rows, and slot supplies the requested
        date and time interval.
        """
        hours = self.room_repository.list_opening_hours(room_id)
        return self._slot_within_hours(slot, hours)

    @staticmethod
    def _slot_within_hours(slot: TimeSlot, hours: list[OpeningHours]) -> bool:
        """
        Return whether a slot fits any opening-hours row for the same weekday.

        slot supplies the requested date/time, and hours contains candidate
        opening intervals for one room.
        """
        weekday = slot.date.weekday()
        start = slot.start_time
        end = slot.end_time
        return any(item.weekday == weekday and item.contains(start, end) for item in hours)

    @staticmethod
    def _blocks_room_change(booking, now) -> bool:
        """
        Return whether a booking should block room deletion or hours changes.

        booking is checked against the current time. Checked-in bookings and
        confirmed bookings that have not ended yet block room changes.
        """
        if booking.status == BookingStatus.CHECKED_IN:
            return True
        return booking.status == BookingStatus.CONFIRMED and booking.time_slot.end_datetime > now


def opening_hours_for_week(room_id: str, open_time: time, close_time: time) -> list[OpeningHours]:
    """
    Create identical opening-hour rows for all seven weekdays.

    room_id is copied into each row, and open_time/close_time define the daily
    interval returned for every weekday.
    """
    return [
        OpeningHours(
            room_id=room_id,
            weekday=weekday,
            open_time=open_time,
            close_time=close_time,
        )
        for weekday in range(DAYS_PER_WEEK)
    ]
