"""
Persist rooms and opening hours in CSV files.

RoomRepository owns file access for room catalogue data. It does not calculate
availability or enforce admin rules such as deletion blocking.
"""

from datetime import time
from pathlib import Path

from mssrb.entity.enums import RoomType
from mssrb.entity.opening_hours import OpeningHours
from mssrb.entity.room import Room
from mssrb.repository.csv_repository import CsvRepository
from mssrb.util.csv_utils import safe_csv_text


class RoomRepository:
    """
    Read, save, and soft-archive room catalogue records.

    Opening hours are kept in a separate CSV file to avoid repeating weekly
    schedules on every room row.
    """

    ROOM_FIELDS = [
        "room_id",
        "room_name",
        "building",
        "location",
        "room_type",
        "capacity",
        "standard_equipment",
        "characteristics",
        "active",
    ]
    OPENING_FIELDS = ["room_id", "weekday", "open_time", "close_time"]

    def __init__(self, data_dir: Path) -> None:
        """
        Create a room repository backed by rooms and opening-hours CSV files.

        data_dir is the folder that contains the CSV data files. Separate
        CsvRepository helpers are kept for room rows and weekly opening hours.
        """
        self.rooms_csv = CsvRepository(data_dir, "rooms.csv", self.ROOM_FIELDS)
        self.opening_csv = CsvRepository(data_dir, "opening_hours.csv", self.OPENING_FIELDS)

    def list_rooms(self, include_inactive: bool = False) -> list[Room]:
        """
        Return active rooms by default, or all rooms when requested.

        include_inactive controls whether soft-archived rooms are included. The
        returned list contains Room entities converted from rooms.csv.
        """
        rooms = [self._room_from_row(row) for row in self.rooms_csv.read_rows()]
        if include_inactive:
            return rooms
        return [room for room in rooms if room.active]

    def find_by_id(self, room_id: str) -> Room | None:
        """
        Find a room by ID, including inactive historical rooms.

        room_id is matched exactly against rooms.csv. The matching Room is
        returned, or None when it is not found.
        """
        for room in self.list_rooms(include_inactive=True):
            if room.room_id == room_id:
                return room
        return None

    def save_room(self, room: Room) -> None:
        """
        Insert or replace a room row in rooms.csv.

        room is matched by room_id. The CSV file is rewritten with the updated
        row, or appended when no existing row has that ID.
        """
        rows = self.rooms_csv.read_rows()
        room_row = self._room_to_row(room)
        for index, row in enumerate(rows):
            if row["room_id"] == room.room_id:
                rows[index] = room_row
                self.rooms_csv.write_rows(rows)
                return
        rows.append(room_row)
        self.rooms_csv.write_rows(rows)

    def list_opening_hours(self, room_id: str) -> list[OpeningHours]:
        """
        Return opening-hour rows for one room.

        room_id is matched exactly against opening_hours.csv. The returned list
        contains OpeningHours entities for that room only.
        """
        return [self._opening_from_row(row) for row in self.opening_csv.read_rows() if row["room_id"] == room_id]

    def replace_opening_hours(self, room_id: str, opening_hours: list[OpeningHours]) -> None:
        """
        Replace all opening-hour rows for one room.

        room_id selects the rows to remove, and opening_hours supplies the new
        weekly schedule. The opening_hours.csv file is rewritten.
        """
        rows = [row for row in self.opening_csv.read_rows() if row["room_id"] != room_id]
        rows.extend(self._opening_to_row(hours) for hours in opening_hours)
        self.opening_csv.write_rows(rows)

    @staticmethod
    def new_room_id() -> str:
        """
        Return a new room ID.

        The returned ID uses the room prefix for readability in CSV files.
        """
        return CsvRepository.new_id("room")

    def _room_from_row(self, row: dict[str, str]) -> Room:
        """
        Convert one rooms.csv row into a Room entity.

        row must follow ROOM_FIELDS. Room type, capacity, and active status are
        parsed into the types used by the entity layer.
        """
        return Room(
            room_id=row["room_id"],
            room_name=row["room_name"],
            building=row["building"],
            location=row["location"],
            room_type=RoomType(row["room_type"]),
            capacity=int(row["capacity"]),
            standard_equipment=row["standard_equipment"],
            characteristics=row["characteristics"],
            active=row["active"] == "True",
        )

    def _room_to_row(self, room: Room) -> dict[str, str]:
        """
        Convert a Room entity into the fixed rooms.csv schema.

        room supplies the catalogue data to serialize. Free-text room fields are
        escaped for CSV safety before the row dictionary is returned.
        """
        return {
            "room_id": room.room_id,
            "room_name": safe_csv_text(room.room_name),
            "building": safe_csv_text(room.building),
            "location": safe_csv_text(room.location),
            "room_type": room.room_type.value,
            "capacity": str(room.capacity),
            "standard_equipment": safe_csv_text(room.standard_equipment),
            "characteristics": safe_csv_text(room.characteristics),
            "active": str(room.active),
        }

    def _opening_from_row(self, row: dict[str, str]) -> OpeningHours:
        """
        Convert one opening_hours.csv row into an OpeningHours entity.

        row must follow OPENING_FIELDS. Weekday and time strings are parsed into
        the types used by the OpeningHours entity.
        """
        return OpeningHours(
            room_id=row["room_id"],
            weekday=int(row["weekday"]),
            open_time=time.fromisoformat(row["open_time"]),
            close_time=time.fromisoformat(row["close_time"]),
        )

    def _opening_to_row(self, opening_hours: OpeningHours) -> dict[str, str]:
        """
        Convert an OpeningHours entity into the fixed CSV schema.

        opening_hours supplies one room/day interval to serialize for
        opening_hours.csv.
        """
        return {
            "room_id": opening_hours.room_id,
            "weekday": str(opening_hours.weekday),
            "open_time": opening_hours.open_time.isoformat(timespec="minutes"),
            "close_time": opening_hours.close_time.isoformat(timespec="minutes"),
        }
