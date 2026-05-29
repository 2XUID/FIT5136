"""
Define the admin account entity for the MSSRB domain model.

Admins can manage rooms and booking statuses through service-layer rules, but
they do not gain unsupported powers such as password resets, price editing, or
student-account management.
"""

from dataclasses import dataclass
from datetime import datetime

from mssrb.entity.account import Account
from mssrb.entity.enums import Role


@dataclass
class Admin(Account):
    """
    Represent a Monash admin account.

    The constructor fixes the inherited role to Role.ADMIN so callers cannot
    accidentally create an admin object with a student role.
    """

    admin_id: str

    def __init__(
        self,
        account_id: str,
        first_name: str,
        last_name: str,
        email: str,
        password_hash: str,
        created_at: datetime,
        admin_id: str,
    ) -> None:
        """
        Create an admin account with the admin role.

        The common account details are initialized by Account, and admin_id
        is stored on this entity.
        """
        super().__init__(
            account_id=account_id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password_hash=password_hash,
            role=Role.ADMIN,
            created_at=created_at,
        )
        self.admin_id = admin_id
