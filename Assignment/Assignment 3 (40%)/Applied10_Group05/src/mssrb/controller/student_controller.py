"""
Expose student profile, history, and status use cases to boundary code.

The controller keeps the student menu focused on terminal interaction while
services and repositories provide validated data.
"""

from mssrb.entity.student import Student
from mssrb.service.auth_service import AuthService
from mssrb.service.booking_service import BookingService
from mssrb.service.cancellation_service import CancellationService
from mssrb.service.funds_service import FundsService
from mssrb.service.package_service import PackageService


class StudentController:
    """
    Coordinate student profile, booking history, funds history, packages, and conduct records.

    The controller gathers student-facing data from services without owning the
    underlying business rules.
    """

    def __init__(
        self,
        auth_service: AuthService,
        funds_service: FundsService,
        package_service: PackageService,
        booking_service: BookingService,
        cancellation_service: CancellationService,
    ) -> None:
        """
        Create a student controller with the services used by the student menu.

        auth_service updates profile details, funds_service reads balances and
        transactions, package_service reads package rows, booking_service reads
        bookings, and cancellation_service reads conduct records.
        """
        self.auth_service = auth_service
        self.funds_service = funds_service
        self.package_service = package_service
        self.booking_service = booking_service
        self.cancellation_service = cancellation_service

    def profile(self, student_account_id: str) -> Student:
        """
        Return the student's current profile and balance.

        student_account_id selects the saved Student returned from FundsService.
        """
        return self.funds_service.get_student(student_account_id)

    def update_phone(self, student_account_id: str, phone: str) -> Student:
        """
        Update the student's phone number through AuthService.

        student_account_id selects the student, and phone is the replacement
        phone number. The updated Student is returned.
        """
        return self.auth_service.update_student_phone(student_account_id, phone)

    def bookings(self, student_account_id: str):
        """
        Return the student's booking history.

        student_account_id selects the student's booking records.
        """
        return self.booking_service.list_student_bookings(student_account_id)

    def transactions(self, student_account_id: str):
        """
        Return the student's internal funds transaction history.

        student_account_id selects the student's transaction records.
        """
        return self.funds_service.list_transactions(student_account_id)

    def packages(self, student_account_id: str):
        """
        Return the student's package purchase records.

        student_account_id selects the student's package rows.
        """
        return self.package_service.list_packages(student_account_id)

    def strikes(self, student_account_id: str):
        """
        Return the student's conduct strikes.

        student_account_id selects the student's strike records.
        """
        return self.cancellation_service.list_strikes(student_account_id)

    def bans(self, student_account_id: str):
        """
        Return the student's booking bans.

        student_account_id selects the student's ban records.
        """
        return self.cancellation_service.list_bans(student_account_id)
