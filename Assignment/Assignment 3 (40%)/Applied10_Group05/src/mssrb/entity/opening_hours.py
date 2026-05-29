"""
Define room opening-hour records for availability validation.

Opening hours are persisted separately from rooms so admin users can change
standard room hours while the service checks active/future booking conflicts.
"""

from dataclasses import dataclass
from datetime import time


@dataclass
class OpeningHours:
    """
    Represent the opening and closing time for one room weekday.

    The weekday uses Python's convention where Monday is 0 and Sunday is 6.
    """

    room_id: str
    weekday: int
    open_time: time
    close_time: time

    def contains(self, start: time, end: time) -> bool:
        """Return True when a requested interval is fully inside opening hours."""
        return self.open_time <= start and end <= self.close_time
