"""
Define reusable time-slot behaviour for bookings and availability checks.

The value object keeps date, start time, duration, and overlap logic together so
services can compare bookings consistently.
"""

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from decimal import Decimal

from mssrb.util.constants import MINUTES_PER_HOUR


@dataclass(frozen=True)
class TimeSlot:
    """
    Represent an immutable booking interval.

    Duration is stored in hours because booking rules use half-hour increments,
    room-specific minimums, and payment calculations based on hourly prices.
    """

    date: date
    start_time: time
    duration_hours: Decimal

    @property
    def start_datetime(self) -> datetime:
        """Return the slot start as a datetime for comparison with the clock."""
        return datetime.combine(self.date, self.start_time)

    @property
    def end_datetime(self) -> datetime:
        """Return the calculated end datetime based on the decimal-hour duration."""
        minutes = int(self.duration_hours * Decimal(MINUTES_PER_HOUR))
        return self.start_datetime + timedelta(minutes=minutes)

    @property
    def end_time(self) -> time:
        """Return the calculated end time used by opening-hour checks."""
        return self.end_datetime.time()

    def overlaps(self, other: "TimeSlot") -> bool:
        """Return True when two slots share any time interval."""
        return self.start_datetime < other.end_datetime and other.start_datetime < self.end_datetime
