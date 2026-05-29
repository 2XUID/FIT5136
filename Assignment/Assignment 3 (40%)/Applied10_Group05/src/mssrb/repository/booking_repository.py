"""
Persist MSSRB booking records in bookings.csv.

The repository stores historical booking state and payment breakdown fields.
Booking validation, checkout decisions, and cancellation rules remain in the
service layer.
"""

from datetime import date, datetime, time
from decimal import Decimal
from pathlib import Path

from mssrb.entity.booking import Booking
from mssrb.entity.enums import BookingStatus
from mssrb.entity.time_slot import TimeSlot
from mssrb.repository.csv_repository import CsvRepository


class BookingRepository:
    """
    Read, find, and save booking records in CSV storage.

    save_booking performs an upsert because booking status changes are stored by
    rewriting the same booking row rather than deleting booking history.
    """

    FIELDNAMES = [
        "booking_id",
        "student_account_id",
        "room_id",
        "date",
        "start_time",
        "duration_hours",
        "status",
        "room_charge",
        "room_payment_amount",
        "package_hours_applied",
        "promo_code",
        "promo_discount",
        "equipment_requested",
        "deposit_id",
        "created_at",
        "check_in_at",
        "check_out_at",
    ]

    def __init__(self, data_dir: Path) -> None:
        """
        Create a booking repository backed by bookings.csv.

        data_dir is the folder that contains the CSV data files. The repository
        stores a CsvRepository helper for booking rows.
        """
        self.csv = CsvRepository(data_dir, "bookings.csv", self.FIELDNAMES)

    def list_bookings(self) -> list[Booking]:
        """
        Return all booking records, including historical statuses.

        The returned list contains Booking entities converted from every row in
        bookings.csv.
        """
        return [self._from_row(row) for row in self.csv.read_rows()]

    def find_by_id(self, booking_id: str) -> Booking | None:
        """
        Find a booking by booking ID.

        booking_id is matched exactly against bookings.csv. The matching
        Booking is returned, or None when it is not found.
        """
        for booking in self.list_bookings():
            if booking.booking_id == booking_id:
                return booking
        return None

    def save_booking(self, booking: Booking) -> None:
        """
        Insert or replace a booking row in bookings.csv.

        booking is matched by booking_id. The CSV file is rewritten with the
        updated row, or appended when no existing row has that ID.
        """
        rows = self.csv.read_rows()
        booking_row = self._to_row(booking)
        for index, row in enumerate(rows):
            if row["booking_id"] == booking.booking_id:
                rows[index] = booking_row
                self.csv.write_rows(rows)
                return
        rows.append(booking_row)
        self.csv.write_rows(rows)

    @staticmethod
    def new_booking_id() -> str:
        """
        Return a new booking ID.

        The returned ID uses the booking prefix for readability in CSV files.
        """
        return CsvRepository.new_id("booking")

    def _from_row(self, row: dict[str, str]) -> Booking:
        """
        Convert one bookings.csv row into a Booking entity.

        row must follow FIELDNAMES. Date, time, Decimal, status, and optional
        check-in/check-out values are parsed into domain types.
        """
        slot = TimeSlot(
            date=date.fromisoformat(row["date"]),
            start_time=time.fromisoformat(row["start_time"]),
            duration_hours=Decimal(row["duration_hours"]),
        )
        return Booking(
            booking_id=row["booking_id"],
            student_account_id=row["student_account_id"],
            room_id=row["room_id"],
            time_slot=slot,
            status=BookingStatus(row["status"]),
            room_charge=Decimal(row["room_charge"]),
            room_payment_amount=Decimal(row["room_payment_amount"]),
            package_hours_applied=Decimal(row["package_hours_applied"]),
            promo_code=row["promo_code"],
            promo_discount=Decimal(row["promo_discount"]),
            equipment_requested=row["equipment_requested"] == "True",
            deposit_id=row["deposit_id"],
            created_at=datetime.fromisoformat(row["created_at"]),
            check_in_at=datetime.fromisoformat(row["check_in_at"]) if row["check_in_at"] else None,
            check_out_at=datetime.fromisoformat(row["check_out_at"]) if row["check_out_at"] else None,
        )

    def _to_row(self, booking: Booking) -> dict[str, str]:
        """
        Convert a Booking entity into the fixed CSV schema.

        booking supplies the domain data to serialize. Optional check-in and
        check-out datetimes are written as blank cells when absent.
        """
        return {
            "booking_id": booking.booking_id,
            "student_account_id": booking.student_account_id,
            "room_id": booking.room_id,
            "date": booking.time_slot.date.isoformat(),
            "start_time": booking.time_slot.start_time.isoformat(timespec="minutes"),
            "duration_hours": str(booking.time_slot.duration_hours),
            "status": booking.status.value,
            "room_charge": str(booking.room_charge),
            "room_payment_amount": str(booking.room_payment_amount),
            "package_hours_applied": str(booking.package_hours_applied),
            "promo_code": booking.promo_code,
            "promo_discount": str(booking.promo_discount),
            "equipment_requested": str(booking.equipment_requested),
            "deposit_id": booking.deposit_id,
            "created_at": booking.created_at.isoformat(timespec="seconds"),
            "check_in_at": booking.check_in_at.isoformat(timespec="seconds") if booking.check_in_at else "",
            "check_out_at": booking.check_out_at.isoformat(timespec="seconds") if booking.check_out_at else "",
        }
