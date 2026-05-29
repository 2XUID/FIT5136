"""
Persist small-room package purchases in packages.csv.

The repository stores package-hour balances but leaves entitlement purchase,
consumption, and restoration rules to PackageService.
"""

from datetime import datetime
from decimal import Decimal
from pathlib import Path

from mssrb.entity.package import PackagePurchase
from mssrb.repository.csv_repository import CsvRepository


class PackageRepository:
    """
    Read, find, and save package purchase records.

    Package records are updated as hours are consumed or restored so purchase
    history and remaining entitlement stay visible in CSV.
    """

    FIELDNAMES = [
        "package_id",
        "student_account_id",
        "purchased_hours",
        "hours_remaining",
        "price",
        "purchased_at",
    ]

    def __init__(self, data_dir: Path) -> None:
        """
        Create a package repository backed by packages.csv.

        data_dir is the folder that contains the CSV data files. The repository
        stores a CsvRepository helper for package purchase rows.
        """
        self.csv = CsvRepository(data_dir, "packages.csv", self.FIELDNAMES)

    def list_packages(self) -> list[PackagePurchase]:
        """
        Return all package purchase records.

        The returned list contains PackagePurchase entities converted from
        every row in packages.csv.
        """
        return [self._from_row(row) for row in self.csv.read_rows()]

    def list_for_student(self, student_account_id: str) -> list[PackagePurchase]:
        """
        Return package records for one student.

        student_account_id is matched exactly against package rows. The
        returned list contains only that student's package purchases.
        """
        return [pkg for pkg in self.list_packages() if pkg.student_account_id == student_account_id]

    def save_package(self, package: PackagePurchase) -> None:
        """
        Insert or replace a package row in packages.csv.

        package is matched by package_id. The CSV file is rewritten with the
        updated row, or appended when no existing row has that ID.
        """
        rows = self.csv.read_rows()
        package_row = self._to_row(package)
        for index, row in enumerate(rows):
            if row["package_id"] == package.package_id:
                rows[index] = package_row
                self.csv.write_rows(rows)
                return
        rows.append(package_row)
        self.csv.write_rows(rows)

    @staticmethod
    def new_package_id() -> str:
        """
        Return a new package purchase ID.

        The returned ID uses the package prefix for readability in CSV files.
        """
        return CsvRepository.new_id("pkg")

    def _from_row(self, row: dict[str, str]) -> PackagePurchase:
        """
        Convert one packages.csv row into a PackagePurchase entity.

        row must follow FIELDNAMES. Hours, price, and purchase time are parsed
        into domain types.
        """
        return PackagePurchase(
            package_id=row["package_id"],
            student_account_id=row["student_account_id"],
            purchased_hours=Decimal(row["purchased_hours"]),
            hours_remaining=Decimal(row["hours_remaining"]),
            price=Decimal(row["price"]),
            purchased_at=datetime.fromisoformat(row["purchased_at"]),
        )

    def _to_row(self, package: PackagePurchase) -> dict[str, str]:
        """
        Convert a PackagePurchase entity into the fixed CSV schema.

        package supplies the purchase and remaining-hours data to serialize for
        packages.csv.
        """
        return {
            "package_id": package.package_id,
            "student_account_id": package.student_account_id,
            "purchased_hours": str(package.purchased_hours),
            "hours_remaining": str(package.hours_remaining),
            "price": str(package.price),
            "purchased_at": package.purchased_at.isoformat(timespec="seconds"),
        }
