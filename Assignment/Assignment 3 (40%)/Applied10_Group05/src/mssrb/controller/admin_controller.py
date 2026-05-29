"""
Expose admin room and booking-status use cases to boundary code.

AdminController delegates to services that enforce unsupported-feature limits,
deposit handling, no-show rules, and room deletion constraints.
"""

from decimal import Decimal

from mssrb.entity.booking import Booking
from mssrb.entity.enums import BookingStatus, RoomType
from mssrb.entity.opening_hours import OpeningHours
from mssrb.entity.room import Room
from mssrb.service.admin_service import AdminService


class AdminController:
    """
    Coordinate admin-facing room management and booking status actions.

    The controller forwards admin menu requests to AdminService, where room and
    booking business rules are enforced.
    """

    def __init__(self, admin_service: AdminService) -> None:
        """
        Create an admin controller with its service dependency.

        admin_service handles room management, booking status changes, no-show
        handling, and equipment deposit settlement.
        """
        self.admin_service = admin_service

    def list_rooms(self) -> list[Room]:
        """
        Return active rooms for the admin catalogue view.

        The returned list comes from AdminService and excludes inactive rooms.
        """
        return self.admin_service.list_rooms()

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
        Create a room through AdminService and RoomService.

        The room details and opening_hours are forwarded to the service layer.
        The created Room is returned.
        """
        return self.admin_service.create_room(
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
        Update a room's standard equipment description.

        room_id selects the room, and standard_equipment is forwarded as the
        replacement description. The updated Room is returned.
        """
        return self.admin_service.update_standard_equipment(room_id, standard_equipment)

    def update_opening_hours(self, room_id: str, opening_hours: list[OpeningHours]) -> None:
        """
        Replace room opening hours after conflict checks.

        room_id selects the room, and opening_hours supplies the replacement
        weekly schedule.
        """
        self.admin_service.update_opening_hours(room_id, opening_hours)

    def delete_room(self, room_id: str) -> None:
        """
        Soft-delete a room when active/future bookings do not block it.

        room_id selects the room to pass to AdminService for deletion checks.
        """
        self.admin_service.delete_room(room_id)

    def list_bookings(self) -> list[Booking]:
        """
        Return all bookings for admin status management.

        The returned list includes current and historical booking statuses.
        """
        return self.admin_service.list_bookings()

    def sorted_bookings(
        self,
        bookings: list[Booking],
        statuses: set[BookingStatus] | None = None,
    ) -> list[Booking]:
        """
        Return admin booking records in nearest-time order.

        bookings supplies the records to sort, and statuses optionally filters
        them before sorting. The sorted list is returned.
        """
        return self.admin_service.sorted_bookings(bookings, statuses)

    def check_in(self, booking_id: str) -> None:
        """
        Mark a confirmed booking as checked in.

        booking_id selects the booking that AdminService validates and updates.
        """
        self.admin_service.check_in(booking_id)

    def check_out(
        self,
        booking_id: str,
        equipment_returned: bool = True,
        damage_amount: Decimal = Decimal("0.00"),
        damage_description: str = "",
    ) -> None:
        """
        Mark a checked-in booking as checked out and settle deposits.

        booking_id selects the booking. equipment_returned, damage_amount, and
        damage_description are passed to AdminService for deposit settlement.
        """
        self.admin_service.check_out(
            booking_id,
            equipment_returned,
            damage_amount,
            damage_description,
        )

    def mark_no_show(self, booking_id: str) -> dict[str, object]:
        """
        Mark a confirmed booking as no-show and apply no-show outcomes.

        booking_id selects the booking. The returned dictionary contains refund,
        deposit, strike, and ban outcomes.
        """
        return self.admin_service.mark_no_show(booking_id)

    def confirm_show(self, booking_id: str) -> dict[str, object]:
        """
        Correct a no-show booking back to confirmed and roll back conduct effects.

        booking_id selects the no-show booking. The returned dictionary contains
        the corrected booking and removed conduct records.
        """
        return self.admin_service.confirm_show(booking_id)
