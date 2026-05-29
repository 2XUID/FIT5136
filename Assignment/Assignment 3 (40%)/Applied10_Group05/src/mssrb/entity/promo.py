"""
Define promo-code redemption records for MSSRB checkout.

The current confirmed promo is NEWBIE20, which is available once for the first
eligible small-room booking only.
"""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass
class PromoCodeRedemption:
    """
    Record a successful promo-code use against a booking.

    Persisting redemptions separately lets the service reject reuse without
    changing the booking CSV format.
    """

    redemption_id: str
    student_account_id: str
    booking_id: str
    promo_code: str
    discount_amount: Decimal
    redeemed_at: datetime
