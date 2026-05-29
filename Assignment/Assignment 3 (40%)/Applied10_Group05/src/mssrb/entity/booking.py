"""
Define booking records for confirmed MSSRB study-room reservations.

Bookings are created only after checkout confirmation. They keep enough payment,
package, promo, equipment, and status information for cancellation, no-show, and
admin check-in/check-out workflows without recalculating historical charges.
"""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from mssrb.entity.enums import BookingStatus
from mssrb.entity.time_slot import TimeSlot


@dataclass
class Booking:
    """
    Represent a persisted room booking.

    Bookings are not edited or directly deleted after creation; later workflows
    change the status to cancelled, checked in, checked out, or no-show.
    """

    booking_id: str
    student_account_id: str
    room_id: str
    time_slot: TimeSlot
    status: BookingStatus
    room_charge: Decimal
    room_payment_amount: Decimal
    package_hours_applied: Decimal
    promo_code: str
    promo_discount: Decimal
    equipment_requested: bool
    deposit_id: str
    created_at: datetime
    check_in_at: datetime | None = None
    check_out_at: datetime | None = None
