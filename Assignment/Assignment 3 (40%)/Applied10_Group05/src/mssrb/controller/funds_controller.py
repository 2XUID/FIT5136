"""
Expose funds and package use cases to boundary code.

The controller delegates to services that validate top-up limits, package
purchase cost, and entitlement records.
"""

from decimal import Decimal

from mssrb.entity.package import PackagePurchase
from mssrb.entity.transaction import Transaction
from mssrb.service.funds_service import FundsService
from mssrb.service.package_service import PackageService


class FundsController:
    """
    Coordinate student fund top-ups, transaction history, and package purchases.

    The controller delegates money and entitlement rules to FundsService and
    PackageService.
    """

    def __init__(self, funds_service: FundsService, package_service: PackageService) -> None:
        """
        Create a funds controller with fund and package services.

        funds_service handles internal balance and transaction history, while
        package_service handles package purchases and package records.
        """
        self.funds_service = funds_service
        self.package_service = package_service

    def top_up(self, student_account_id: str, amount: Decimal) -> Transaction:
        """
        Top up a student's internal balance.

        student_account_id selects the student, and amount is the requested
        internal top-up. The created Transaction is returned.
        """
        return self.funds_service.top_up(student_account_id, amount)

    def list_transactions(self, student_account_id: str) -> list[Transaction]:
        """
        Return a student's transaction history.

        student_account_id selects the transaction rows returned from the funds
        service.
        """
        return self.funds_service.list_transactions(student_account_id)

    def purchase_package(self, student_account_id: str) -> PackagePurchase:
        """
        Purchase the fixed 12-hour small-room package.

        student_account_id selects the buyer. The saved PackagePurchase is
        returned after the service records the purchase.
        """
        return self.package_service.purchase_package(student_account_id)

    def list_packages(self, student_account_id: str) -> list[PackagePurchase]:
        """
        Return a student's package records.

        student_account_id selects the package rows returned from the package
        service.
        """
        return self.package_service.list_packages(student_account_id)
