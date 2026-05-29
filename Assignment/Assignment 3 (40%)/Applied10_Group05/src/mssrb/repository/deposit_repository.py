"""
Persist equipment deposit records in deposits.csv.

DepositRepository records the lifecycle of additional-equipment deposit holds,
refunds, and deductions. It does not decide when a deposit is required.
"""

from datetime import datetime
from decimal import Decimal
from pathlib import Path

from mssrb.entity.deposit import Deposit
from mssrb.entity.enums import DepositStatus
from mssrb.repository.csv_repository import CsvRepository
from mssrb.util.csv_utils import safe_csv_text


class DepositRepository:
    """
    Read, find, and save equipment deposit records.

    save_deposit performs an upsert because deposit status changes as bookings
    are cancelled, checked out, or marked no-show.
    """

    FIELDNAMES = [
        "deposit_id",
        "booking_id",
        "student_account_id",
        "amount",
        "status",
        "held_at",
        "refunded_at",
        "damage_deducted",
        "damage_description",
    ]

    def __init__(self, data_dir: Path) -> None:
        """
        Create a deposit repository backed by deposits.csv.

        data_dir is the folder that contains the CSV data files. The repository
        stores a CsvRepository helper for equipment deposit rows.
        """
        self.csv = CsvRepository(data_dir, "deposits.csv", self.FIELDNAMES)

    def list_deposits(self) -> list[Deposit]:
        """
        Return all deposit records from CSV.

        The returned list contains Deposit entities converted from every row in
        deposits.csv.
        """
        return [self._from_row(row) for row in self.csv.read_rows()]

    def find_by_id(self, deposit_id: str) -> Deposit | None:
        """
        Find a deposit by deposit ID.

        deposit_id is matched exactly against deposits.csv. The matching
        Deposit is returned, or None when it is not found.
        """
        for deposit in self.list_deposits():
            if deposit.deposit_id == deposit_id:
                return deposit
        return None

    def save_deposit(self, deposit: Deposit) -> None:
        """
        Insert or replace a deposit row in deposits.csv.

        deposit is matched by deposit_id. The CSV file is rewritten with the
        updated row, or appended when no existing row has that ID.
        """
        rows = self.csv.read_rows()
        deposit_row = self._to_row(deposit)
        for index, row in enumerate(rows):
            if row["deposit_id"] == deposit.deposit_id:
                rows[index] = deposit_row
                self.csv.write_rows(rows)
                return
        rows.append(deposit_row)
        self.csv.write_rows(rows)

    @staticmethod
    def new_deposit_id() -> str:
        """
        Return a new equipment deposit ID.

        The returned ID uses the deposit prefix for readability in CSV files.
        """
        return CsvRepository.new_id("dep")

    def _from_row(self, row: dict[str, str]) -> Deposit:
        """
        Convert one deposits.csv row into a Deposit entity.

        row must follow FIELDNAMES. Decimal amounts, status, and optional refund
        time are parsed into domain types.
        """
        return Deposit(
            deposit_id=row["deposit_id"],
            booking_id=row["booking_id"],
            student_account_id=row["student_account_id"],
            amount=Decimal(row["amount"]),
            status=DepositStatus(row["status"]),
            held_at=datetime.fromisoformat(row["held_at"]),
            refunded_at=datetime.fromisoformat(row["refunded_at"]) if row["refunded_at"] else None,
            damage_deducted=Decimal(row["damage_deducted"]),
            damage_description=row["damage_description"],
        )

    def _to_row(self, deposit: Deposit) -> dict[str, str]:
        """
        Convert a Deposit entity into the fixed CSV schema.

        deposit supplies the lifecycle state to serialize. Optional refund time
        is written as a blank cell when absent, and damage text is escaped for
        CSV safety.
        """
        return {
            "deposit_id": deposit.deposit_id,
            "booking_id": deposit.booking_id,
            "student_account_id": deposit.student_account_id,
            "amount": str(deposit.amount),
            "status": deposit.status.value,
            "held_at": deposit.held_at.isoformat(timespec="seconds"),
            "refunded_at": deposit.refunded_at.isoformat(timespec="seconds") if deposit.refunded_at else "",
            "damage_deducted": str(deposit.damage_deducted),
            "damage_description": safe_csv_text(deposit.damage_description),
        }
