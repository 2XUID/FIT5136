"""
Persist promo-code redemption evidence in promo_redemptions.csv.

PromoRepository does not determine promo eligibility. It provides the saved
redemption history needed by BookingService to reject reuse.
"""

from datetime import datetime
from decimal import Decimal
from pathlib import Path

from mssrb.entity.promo import PromoCodeRedemption
from mssrb.repository.csv_repository import CsvRepository


class PromoRepository:
    """
    Read and append promo-code redemption records.

    The repository stores redemption evidence only; promo eligibility checks
    stay in the service layer.
    """

    FIELDNAMES = [
        "redemption_id",
        "student_account_id",
        "booking_id",
        "promo_code",
        "discount_amount",
        "redeemed_at",
    ]

    def __init__(self, data_dir: Path) -> None:
        """
        Create a promo repository backed by promo_redemptions.csv.

        data_dir is the folder that contains the CSV data files. The repository
        stores a CsvRepository helper for promo redemption rows.
        """
        self.csv = CsvRepository(data_dir, "promo_redemptions.csv", self.FIELDNAMES)

    def list_redemptions(self) -> list[PromoCodeRedemption]:
        """
        Return all saved promo redemptions.

        The returned list contains PromoCodeRedemption entities converted from
        every row in promo_redemptions.csv.
        """
        return [self._from_row(row) for row in self.csv.read_rows()]

    def list_for_student(self, student_account_id: str) -> list[PromoCodeRedemption]:
        """
        Return promo redemptions for one student.

        student_account_id is matched exactly against redemption rows. The
        returned list contains only that student's promo history.
        """
        return [red for red in self.list_redemptions() if red.student_account_id == student_account_id]

    def add_redemption(self, redemption: PromoCodeRedemption) -> None:
        """
        Append a successful promo redemption row.

        redemption is converted to the fixed CSV schema and persisted to
        promo_redemptions.csv. Existing redemption rows are not replaced.
        """
        self.csv.append_row(self._to_row(redemption))

    @staticmethod
    def new_redemption_id() -> str:
        """
        Return a new promo redemption ID.

        The returned ID uses the promo prefix for readability in CSV files.
        """
        return CsvRepository.new_id("promo")

    def _from_row(self, row: dict[str, str]) -> PromoCodeRedemption:
        """
        Convert one promo_redemptions.csv row into an entity.

        row must follow FIELDNAMES. Discount amount and redeemed time are parsed
        into domain types.
        """
        return PromoCodeRedemption(
            redemption_id=row["redemption_id"],
            student_account_id=row["student_account_id"],
            booking_id=row["booking_id"],
            promo_code=row["promo_code"],
            discount_amount=Decimal(row["discount_amount"]),
            redeemed_at=datetime.fromisoformat(row["redeemed_at"]),
        )

    def _to_row(self, redemption: PromoCodeRedemption) -> dict[str, str]:
        """
        Convert a PromoCodeRedemption entity into the fixed CSV schema.

        redemption supplies the saved promo use to serialize for
        promo_redemptions.csv.
        """
        return {
            "redemption_id": redemption.redemption_id,
            "student_account_id": redemption.student_account_id,
            "booking_id": redemption.booking_id,
            "promo_code": redemption.promo_code,
            "discount_amount": str(redemption.discount_amount),
            "redeemed_at": redemption.redeemed_at.isoformat(timespec="seconds"),
        }
