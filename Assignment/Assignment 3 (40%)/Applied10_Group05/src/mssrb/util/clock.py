"""
Provide clock abstractions for production code and deterministic tests.

Services receive a Clock instead of calling datetime.now() directly so tests can
exercise booking windows, cancellation timing, bans, and admin check-in rules
without depending on the real current time.
"""

from datetime import datetime


class Clock:
    """Return the current system time for normal application execution."""

    def now(self) -> datetime:
        """Return the current datetime."""
        return datetime.now()


class FixedClock(Clock):
    """Return a controllable fixed datetime for unit tests."""

    def __init__(self, fixed_now: datetime) -> None:
        """
        Create a fixed clock with the supplied datetime.

        fixed_now is stored as the datetime returned by now until set_now
        changes it.
        """
        self._fixed_now = fixed_now

    def now(self) -> datetime:
        """Return the configured fixed datetime."""
        return self._fixed_now

    def set_now(self, fixed_now: datetime) -> None:
        """
        Move the fixed datetime to support time-dependent test scenarios.

        fixed_now replaces the datetime returned by future now calls.
        """
        self._fixed_now = fixed_now
