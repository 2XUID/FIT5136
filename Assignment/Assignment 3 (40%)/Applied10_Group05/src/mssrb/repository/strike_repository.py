"""
Persist conduct strikes and booking bans.

StrikeRepository stores conduct records only. ConductService decides when a
strike is created, corrected, and when three strikes trigger a ban.
"""

from datetime import date, datetime
from pathlib import Path

from mssrb.entity.ban import BookingBan
from mssrb.entity.enums import BanStatus, StrikeType
from mssrb.entity.strike import Strike
from mssrb.repository.csv_repository import CsvRepository
from mssrb.util.csv_utils import safe_csv_text


class StrikeRepository:
    """
    Read and write strike and ban CSV records.

    Strikes and bans are separate files because strikes are normally evidence
    rows while bans may be updated from active to expired. Admin no-show
    corrections can remove the no-show strike tied to the corrected booking.
    """

    STRIKE_FIELDS = ["strike_id", "student_account_id", "strike_type", "occurred_at", "reason"]
    BAN_FIELDS = ["ban_id", "student_account_id", "start_date", "end_date", "status", "reason"]

    def __init__(self, data_dir: Path) -> None:
        """
        Create a strike repository backed by strikes.csv and bans.csv.

        data_dir is the folder that contains the CSV data files. Separate
        CsvRepository helpers are kept for append-only strikes and updatable
        booking bans.
        """
        self.strikes_csv = CsvRepository(data_dir, "strikes.csv", self.STRIKE_FIELDS)
        self.bans_csv = CsvRepository(data_dir, "bans.csv", self.BAN_FIELDS)

    def list_strikes(self) -> list[Strike]:
        """
        Return all strike records.

        The returned list contains Strike entities converted from every row in
        strikes.csv.
        """
        return [self._strike_from_row(row) for row in self.strikes_csv.read_rows()]

    def list_for_student(self, student_account_id: str) -> list[Strike]:
        """
        Return strike records for one student.

        student_account_id is matched exactly against strike rows. The returned
        list contains only that student's conduct history.
        """
        return [strike for strike in self.list_strikes() if strike.student_account_id == student_account_id]

    def add_strike(self, strike: Strike) -> None:
        """
        Append one conduct strike row.

        strike is converted to the fixed CSV schema and persisted to
        strikes.csv. Existing strike rows are not replaced.
        """
        self.strikes_csv.append_row(self._strike_to_row(strike))

    def remove_matching_strikes(
        self,
        student_account_id: str,
        strike_type: StrikeType,
        reason: str,
    ) -> list[Strike]:
        """Remove conduct strikes matching a specific corrected event."""
        rows = self.strikes_csv.read_rows()
        kept_rows: list[dict[str, str]] = []
        removed_rows: list[dict[str, str]] = []
        for row in rows:
            if (
                row["student_account_id"] == student_account_id
                and row["strike_type"] == strike_type.value
                and row["reason"] == reason
            ):
                removed_rows.append(row)
            else:
                kept_rows.append(row)
        if removed_rows:
            self.strikes_csv.write_rows(kept_rows)
        return [self._strike_from_row(row) for row in removed_rows]

    def list_bans(self) -> list[BookingBan]:
        """
        Return all booking ban records.

        The returned list contains BookingBan entities converted from every row
        in bans.csv.
        """
        return [self._ban_from_row(row) for row in self.bans_csv.read_rows()]

    def list_bans_for_student(self, student_account_id: str) -> list[BookingBan]:
        """
        Return booking bans for one student.

        student_account_id is matched exactly against ban rows. The returned
        list contains only that student's bans.
        """
        return [ban for ban in self.list_bans() if ban.student_account_id == student_account_id]

    def save_ban(self, ban: BookingBan) -> None:
        """
        Insert or replace a booking ban row.

        ban is matched by ban_id. The bans.csv file is rewritten with the
        updated row, or appended when no existing row has that ID.
        """
        rows = self.bans_csv.read_rows()
        ban_row = self._ban_to_row(ban)
        for index, row in enumerate(rows):
            if row["ban_id"] == ban.ban_id:
                rows[index] = ban_row
                self.bans_csv.write_rows(rows)
                return
        rows.append(ban_row)
        self.bans_csv.write_rows(rows)

    def remove_active_bans_for_student(self, student_account_id: str) -> list[BookingBan]:
        """Remove active booking bans when a corrected strike drops count below the limit."""
        rows = self.bans_csv.read_rows()
        kept_rows: list[dict[str, str]] = []
        removed_rows: list[dict[str, str]] = []
        for row in rows:
            if row["student_account_id"] == student_account_id and row["status"] == BanStatus.ACTIVE.value:
                removed_rows.append(row)
            else:
                kept_rows.append(row)
        if removed_rows:
            self.bans_csv.write_rows(kept_rows)
        return [self._ban_from_row(row) for row in removed_rows]

    @staticmethod
    def new_strike_id() -> str:
        """
        Return a new strike ID.

        The returned ID uses the strike prefix for readability in CSV files.
        """
        return CsvRepository.new_id("strike")

    @staticmethod
    def new_ban_id() -> str:
        """
        Return a new booking ban ID.

        The returned ID uses the ban prefix for readability in CSV files.
        """
        return CsvRepository.new_id("ban")

    def _strike_from_row(self, row: dict[str, str]) -> Strike:
        """
        Convert one strikes.csv row into a Strike entity.

        row must follow STRIKE_FIELDS. Strike type and timestamp are parsed into
        domain types.
        """
        return Strike(
            strike_id=row["strike_id"],
            student_account_id=row["student_account_id"],
            strike_type=StrikeType(row["strike_type"]),
            occurred_at=datetime.fromisoformat(row["occurred_at"]),
            reason=row["reason"],
        )

    def _strike_to_row(self, strike: Strike) -> dict[str, str]:
        """
        Convert a Strike entity into the fixed CSV schema.

        strike supplies the conduct record to serialize. Reason text is escaped
        for CSV safety before the row dictionary is returned.
        """
        return {
            "strike_id": strike.strike_id,
            "student_account_id": strike.student_account_id,
            "strike_type": strike.strike_type.value,
            "occurred_at": strike.occurred_at.isoformat(timespec="seconds"),
            "reason": safe_csv_text(strike.reason),
        }

    def _ban_from_row(self, row: dict[str, str]) -> BookingBan:
        """
        Convert one bans.csv row into a BookingBan entity.

        row must follow BAN_FIELDS. Dates and ban status are parsed into domain
        types.
        """
        return BookingBan(
            ban_id=row["ban_id"],
            student_account_id=row["student_account_id"],
            start_date=date.fromisoformat(row["start_date"]),
            end_date=date.fromisoformat(row["end_date"]),
            status=BanStatus(row["status"]),
            reason=row["reason"],
        )

    def _ban_to_row(self, ban: BookingBan) -> dict[str, str]:
        """
        Convert a BookingBan entity into the fixed CSV schema.

        ban supplies the ban period and status to serialize. Reason text is
        escaped for CSV safety before the row dictionary is returned.
        """
        return {
            "ban_id": ban.ban_id,
            "student_account_id": ban.student_account_id,
            "start_date": ban.start_date.isoformat(),
            "end_date": ban.end_date.isoformat(),
            "status": ban.status.value,
            "reason": safe_csv_text(ban.reason),
        }
