"""
Define shared account data for the MSSRB domain model.

The entity layer stores domain state without terminal input, CSV access, or
business orchestration. Student and admin accounts inherit from this base class
because the confirmed scope supports only those two roles.
"""

from dataclasses import dataclass
from datetime import datetime

from mssrb.entity.enums import Role


@dataclass
class Account:
    """
    Represent common account fields shared by students and admins.

    The role value is restricted by the Role enum so unsupported account types
    such as staff, customer, or super admin are not modelled in the system.
    """

    account_id: str
    first_name: str
    last_name: str
    email: str
    password_hash: str
    role: Role
    created_at: datetime

    def full_name(self) -> str:
        """Return the display name used by the terminal profile screen."""
        return f"{self.first_name} {self.last_name}"
