"""
Define controlled vocabulary for MSSRB domain state.

Enums keep CSV values, service comparisons, and tests aligned with the current
requirement baseline.
"""

from enum import Enum


class Role(str, Enum):
    """Supported account roles in the confirmed MSSRB scope."""

    STUDENT = "STUDENT"
    ADMIN = "ADMIN"


class RoomType(str, Enum):
    """Supported room categories with fixed pricing and capacity rules."""

    SMALL = "SMALL"
    MEDIUM = "MEDIUM"
    LARGE = "LARGE"


class BookingStatus(str, Enum):
    """Lifecycle statuses used for booking, cancellation, and admin workflows."""

    CONFIRMED = "CONFIRMED"
    CANCELLED = "CANCELLED"
    CHECKED_IN = "CHECKED_IN"
    CHECKED_OUT = "CHECKED_OUT"
    NO_SHOW = "NO_SHOW"


class TransactionType(str, Enum):
    """Internal ledger event types persisted to transaction history."""

    TOP_UP = "TOP_UP"
    BOOKING_PAYMENT = "BOOKING_PAYMENT"
    BOOKING_REFUND = "BOOKING_REFUND"
    EQUIPMENT_DEPOSIT_HOLD = "EQUIPMENT_DEPOSIT_HOLD"
    EQUIPMENT_DEPOSIT_REFUND = "EQUIPMENT_DEPOSIT_REFUND"
    EQUIPMENT_DAMAGE_DEDUCTION = "EQUIPMENT_DAMAGE_DEDUCTION"
    PACKAGE_PURCHASE = "PACKAGE_PURCHASE"
    PACKAGE_HOURS_USED = "PACKAGE_HOURS_USED"
    PACKAGE_HOURS_RESTORED = "PACKAGE_HOURS_RESTORED"
    PROMO_DISCOUNT = "PROMO_DISCOUNT"
    NO_SHOW_FORFEITURE = "NO_SHOW_FORFEITURE"


class DepositStatus(str, Enum):
    """Statuses for equipment deposit hold and refund/deduction handling."""

    HELD = "HELD"
    REFUNDED = "REFUNDED"
    PARTIALLY_DEDUCTED = "PARTIALLY_DEDUCTED"
    FULLY_DEDUCTED = "FULLY_DEDUCTED"


class StrikeType(str, Enum):
    """Strike types confirmed by the current requirement baseline."""

    LATE_CANCELLATION = "LATE_CANCELLATION"
    NO_SHOW = "NO_SHOW"


class BanStatus(str, Enum):
    """Statuses for temporary booking bans."""

    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"
