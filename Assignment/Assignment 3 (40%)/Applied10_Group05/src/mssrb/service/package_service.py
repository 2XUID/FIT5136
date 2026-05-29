"""
Manage small-room package purchases and entitlement-hour balances.

Package hours are internal MSSRB entitlements, not money. They can reduce
eligible small-room booking charges and can be restored after cancellation or
no-show according to the relevant refund rule.
"""

from decimal import Decimal

from mssrb.entity.enums import RoomType, TransactionType
from mssrb.entity.package import PackagePurchase, PackageUsage
from mssrb.repository.package_repository import PackageRepository
from mssrb.service.funds_service import FundsService
from mssrb.util.clock import Clock
from mssrb.util.constants import PACKAGE_HOURS, PACKAGE_PRICE
from mssrb.util.exceptions import ValidationError
from mssrb.util.money import money


class PackageService:
    """
    Coordinate package purchase, consumption, restoration, and listing.

    The confirmed package product is AUD 100 for 12 hours and applies only to
    small-room bookings.
    """

    def __init__(
        self,
        package_repository: PackageRepository,
        funds_service: FundsService,
        clock: Clock,
    ) -> None:
        """
        Create a package service with package storage, funds, and a clock.

        package_repository stores package-hour balances, funds_service performs
        the AUD purchase debit, and clock supplies purchase timestamps.
        """
        self.package_repository = package_repository
        self.funds_service = funds_service
        self.clock = clock

    def purchase_package(self, student_account_id: str) -> PackagePurchase:
        """
        Purchase the fixed 12-hour small-room package for AUD 100.

        The funds service debits the student before the package record is saved,
        so the CSV state reflects only completed purchases. student_account_id
        selects the buyer, and the saved PackagePurchase is returned.
        """
        package_id = PackageRepository.new_package_id()
        self.funds_service.debit(
            student_account_id,
            PACKAGE_PRICE,
            TransactionType.PACKAGE_PURCHASE,
            package_id,
            "Purchased 12 small-room booking hours",
        )
        purchase = PackagePurchase(
            package_id=package_id,
            student_account_id=student_account_id,
            purchased_hours=PACKAGE_HOURS,
            hours_remaining=PACKAGE_HOURS,
            price=money(PACKAGE_PRICE),
            purchased_at=self.clock.now(),
        )
        self.package_repository.save_package(purchase)
        return purchase

    def available_hours(self, student_account_id: str) -> Decimal:
        """
        Return the total remaining package hours for a student.

        student_account_id selects the student's package rows. The returned
        Decimal is the sum of all remaining package hours.
        """
        total = Decimal("0.0")
        for package in self.package_repository.list_for_student(student_account_id):
            total += package.hours_remaining
        return total

    def apply_usages(self, student_account_id: str, usages: tuple[PackageUsage, ...]) -> None:
        """
        Write the pre-planned package consumption to the repository.

        Caller must have produced ``usages`` via ``plan_usage`` so validation and
        oldest-first ordering have already been enforced. student_account_id
        selects the package rows to update.
        """
        if not usages:
            return
        packages = {package.package_id: package for package in self.package_repository.list_for_student(student_account_id)}
        for usage in usages:
            package = packages[usage.package_id]
            package.hours_remaining = usage.hours_remaining_after
            self.package_repository.save_package(package)

    def plan_usage(self, student_account_id: str, hours: Decimal, room_type: RoomType) -> tuple[PackageUsage, ...]:
        """
        Return the package rows that would be consumed, without mutating CSV state.

        Package hours apply one-for-one to small-room booking hours. Multiple
        package purchases may be combined, oldest purchase first, so package
        history stays visible instead of merging rows. student_account_id,
        hours, and room_type define the returned PackageUsage plan.
        """
        if hours <= Decimal("0.0"):
            return ()
        if room_type != RoomType.SMALL:
            raise ValidationError("Package hours can only be used for small room bookings.")
        if self.available_hours(student_account_id) < hours:
            raise ValidationError("Insufficient package hours.")
        remaining_to_consume = hours
        usages: list[PackageUsage] = []
        # Consume older package purchases first so each purchase row remains a
        # clear entitlement record instead of merging all hours into one balance.
        for package in self._packages_for_consumption(student_account_id):
            if package.hours_remaining <= Decimal("0.0"):
                continue
            consumed = min(package.hours_remaining, remaining_to_consume)
            usages.append(
                PackageUsage(
                    package_id=package.package_id,
                    hours_applied=consumed,
                    hours_remaining_after=package.hours_remaining - consumed,
                )
            )
            remaining_to_consume -= consumed
            if remaining_to_consume == Decimal("0.0"):
                break
        return tuple(usages)

    def restore_hours(self, student_account_id: str, hours: Decimal) -> Decimal:
        """
        Restore package hours after refund-eligible cancellation or no-show.

        The current implementation restores to the first package record because
        package expiry is not part of the confirmed scope. student_account_id
        selects the package row, and the restored Decimal amount is returned.
        """
        if hours <= Decimal("0.0"):
            return Decimal("0.0")
        packages = self.package_repository.list_for_student(student_account_id)
        if not packages:
            return Decimal("0.0")
        packages[0].hours_remaining += hours
        self.package_repository.save_package(packages[0])
        return hours

    def list_packages(self, student_account_id: str) -> list[PackagePurchase]:
        """
        Return package purchase records for a student.

        student_account_id selects the package rows returned from CSV storage.
        """
        return self.package_repository.list_for_student(student_account_id)

    def _packages_for_consumption(self, student_account_id: str) -> list[PackagePurchase]:
        """
        Return package rows in the confirmed consumption order.

        student_account_id selects the student's package rows. The returned list
        is sorted oldest-first, then by package ID for stable consumption.
        """
        return sorted(
            self.package_repository.list_for_student(student_account_id),
            key=lambda package: (package.purchased_at, package.package_id),
        )
