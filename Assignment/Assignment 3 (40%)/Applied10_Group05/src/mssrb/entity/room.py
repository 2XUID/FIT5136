"""
Define room catalogue records for MSSRB.

Rooms store fixed type, capacity, standard equipment description, and active
state. Availability is calculated from opening hours and bookings rather than
stored as a manually edited room status.
"""

from dataclasses import dataclass
from decimal import Decimal

from mssrb.entity.enums import RoomType
from mssrb.util.constants import ROOM_TYPE_PRICES


@dataclass
class Room:
    """
    Represent a study room in the active or archived room catalogue.

    Room price is derived from room type and is not stored as editable room data,
    matching the confirmed admin limitation.
    """

    room_id: str
    room_name: str
    building: str
    location: str
    room_type: RoomType
    capacity: int
    standard_equipment: str
    characteristics: str
    active: bool = True

    @property
    def hourly_rate(self) -> Decimal:
        """Return the fixed hourly rate for the room's type."""
        return ROOM_TYPE_PRICES[self.room_type]
