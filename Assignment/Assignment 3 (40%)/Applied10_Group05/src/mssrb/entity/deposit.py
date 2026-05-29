"""
Define equipment-deposit records for MSSRB bookings.

The additional equipment bundle uses an AUD 100 internal deposit. The deposit is
tracked separately from room payment so promo discounts and package benefits do
not reduce or remove the equipment hold.
"""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from mssrb.entity.enums import DepositStatus


@dataclass
class Deposit:
    """
    Represent the lifecycle of an additional-equipment deposit hold.

    The record supports full refund, partial deduction, full deduction, and
    damage description evidence for admin check-out handling.
    """

    deposit_id: str
    booking_id: str
    student_account_id: str
    amount: Decimal
    status: DepositStatus
    held_at: datetime
    refunded_at: datetime | None = None
    damage_deducted: Decimal = Decimal("0.00")
    damage_description: str = ""
