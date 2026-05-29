"""
Define booking-ban records for students with repeated conduct strikes.

Ban records let the booking service reject new bookings while preserving the
student account and existing booking history.
"""

from dataclasses import dataclass
from datetime import date

from mssrb.entity.enums import BanStatus


@dataclass
class BookingBan:
    """
    Represent a temporary booking ban.

    The confirmed rule uses three conduct strikes to activate a temporary
    booking ban; expiry is handled by the booking service.
    """

    ban_id: str
    student_account_id: str
    start_date: date
    end_date: date
    status: BanStatus
    reason: str
