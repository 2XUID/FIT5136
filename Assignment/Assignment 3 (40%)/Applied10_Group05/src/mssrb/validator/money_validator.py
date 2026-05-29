"""
Provide money validation rules for internal MSSRB funds.

The application supports internal balance top-ups only. It does not integrate
with external payment gateways, cards, or bank accounts.
"""

from decimal import Decimal

from mssrb.util.constants import TOP_UP_MAX
from mssrb.util.exceptions import ValidationError


class MoneyValidator:
    """Validate internal money amounts before balance changes are saved."""

    @staticmethod
    def validate_top_up(amount: Decimal) -> None:
        """
        Validate that a single top-up is greater than AUD 0 and no more than AUD 1000.

        amount must be greater than AUD 0 and no more than TOP_UP_MAX.
        ValidationError is raised when the amount is outside that range.
        """
        if amount <= Decimal("0.00"):
            raise ValidationError("Top-up amount must be greater than AUD 0.")
        if amount > TOP_UP_MAX:
            raise ValidationError("Single top-up must not exceed AUD 1000.")
