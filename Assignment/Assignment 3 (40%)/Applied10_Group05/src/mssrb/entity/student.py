"""
Define the student account entity for the MSSRB domain model.

Students hold internal MSSRB funds, make room bookings, use package hours, and
receive cancellation strikes or bans through service-layer workflows.
"""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from mssrb.entity.account import Account
from mssrb.entity.enums import Role


@dataclass
class Student(Account):
    """
    Represent a student user with a Monash student ID and internal balance.

    The entity stores state only. Email domain checks, student ID uniqueness,
    balance mutation, and booking limits are enforced by validators and services.
    """

    student_id: str
    phone: str
    balance: Decimal

    def __init__(
        self,
        account_id: str,
        first_name: str,
        last_name: str,
        email: str,
        password_hash: str,
        created_at: datetime,
        student_id: str,
        phone: str,
        balance: Decimal,
    ) -> None:
        """
        Create a student account with the student role.

        The common account details are initialized by Account, while the
        student ID, phone number, and balance are stored on this entity.
        """
        super().__init__(
            account_id=account_id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password_hash=password_hash,
            role=Role.STUDENT,
            created_at=created_at,
        )
        self.student_id = student_id
        self.phone = phone
        self.balance = balance

    def update_phone(self, phone: str) -> None:
        """Update the only profile field students are allowed to edit."""
        self.phone = phone
