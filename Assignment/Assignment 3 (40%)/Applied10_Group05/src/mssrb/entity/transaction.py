"""
Define internal money and entitlement transaction records.

MSSRB stores internal ledger evidence only. The project does not integrate with
external payment gateways, card handling, or bank processing.
"""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from mssrb.entity.enums import TransactionType


@dataclass
class Transaction:
    """
    Represent an internal balance or entitlement history entry.

    The amount field records the ledger movement while balance_after records the
    resulting student balance for audit and display.
    """

    transaction_id: str
    student_account_id: str
    transaction_type: TransactionType
    amount: Decimal
    balance_after: Decimal
    occurred_at: datetime
    reference_id: str
    description: str
