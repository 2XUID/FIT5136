"""
Define package-purchase records for small-room booking entitlements.

The confirmed package deal is AUD 100 for 12 hours that can only be applied to
small-room bookings.
"""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass
class PackagePurchase:
    """
    Represent a student's purchased small-room package balance.

    Remaining hours are persisted so cancellation can restore entitlement hours
    and later bookings can consume the oldest available package record.
    """

    package_id: str
    student_account_id: str
    purchased_hours: Decimal
    hours_remaining: Decimal
    price: Decimal
    purchased_at: datetime


@dataclass(frozen=True)
class PackageUsage:
    """Represent planned or committed package-hour use for one package row."""

    package_id: str
    hours_applied: Decimal
    hours_remaining_after: Decimal
