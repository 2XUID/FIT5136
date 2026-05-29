"""
Provide shared Decimal formatting helpers for MSSRB money and package hours.

Money is stored and displayed with Decimal to avoid floating-point rounding
errors in balances, refunds, deposits, and package-hour calculations.
"""

from decimal import ROUND_HALF_UP, Decimal

from mssrb.util.constants import CURRENCY

TWOPLACES = Decimal("0.01")


def money(value: Decimal | int | str) -> Decimal:
    """
    Return a Decimal rounded to cents using standard half-up rounding.

    value may be a Decimal, integer, or numeric string. The returned Decimal is
    suitable for balances, refunds, deposits, and transaction records.
    """
    return Decimal(str(value)).quantize(TWOPLACES, rounding=ROUND_HALF_UP)


def decimal_hours(value: Decimal | int | str) -> Decimal:
    """
    Return a Decimal rounded to one decimal place for package-hour values.

    value may be a Decimal, integer, or numeric string. The returned Decimal is
    used for booking durations and package-hour balances.
    """
    return Decimal(str(value)).quantize(Decimal("0.1"))


def format_money(value: Decimal | int | str) -> str:
    """
    Return a user-facing AUD money string for terminal output.

    value is rounded with money before being combined with the AUD currency
    label. The returned string is for display, not further calculation.
    """
    return f"{CURRENCY} {money(value)}"
