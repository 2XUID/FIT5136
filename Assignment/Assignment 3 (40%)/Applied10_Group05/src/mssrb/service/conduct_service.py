"""
Manage student conduct records for strikes and booking bans.

ConductService keeps strike/ban persistence and reset-window rules in one place
so booking and cancellation workflows do not depend directly on CSV repositories.
"""

from datetime import date, datetime, timedelta

from mssrb.entity.ban import BookingBan
from mssrb.entity.enums import BanStatus, StrikeType
from mssrb.entity.strike import Strike
from mssrb.repository.strike_repository import StrikeRepository
from mssrb.util.constants import BAN_DAYS, STRIKE_LIMIT
from mssrb.util.exceptions import ValidationError


class ConductService:
    """Coordinate conduct strikes and temporary booking bans."""

    def __init__(self, strike_repository: StrikeRepository) -> None:
        """
        Create a conduct service with strike and ban persistence.

        strike_repository stores conduct strikes and booking bans in CSV files.
        """
        self.strike_repository = strike_repository

    def list_strikes(self, student_account_id: str) -> list[Strike]:
        """
        Return conduct strike records for one student.

        student_account_id selects the student's saved strike rows.
        """
        return self.strike_repository.list_for_student(student_account_id)

    def list_bans(self, student_account_id: str) -> list[BookingBan]:
        """
        Return booking ban records for one student.

        student_account_id selects the student's saved booking ban rows.
        """
        return self.strike_repository.list_bans_for_student(student_account_id)

    def validate_booking_allowed(self, student_account_id: str, today: date) -> None:
        """
        Reject new bookings for active bans and lazily expire old bans.

        student_account_id selects the student being checked, and today is the
        date used to compare ban windows. Expired bans are saved back to CSV.
        """
        for ban in self.list_bans(student_account_id):
            if ban.status == BanStatus.ACTIVE and ban.start_date <= today <= ban.end_date:
                raise ValidationError(f"Student is banned from new bookings until {ban.end_date.isoformat()}.")
            if ban.status == BanStatus.ACTIVE and today > ban.end_date:
                ban.status = BanStatus.EXPIRED
                self.strike_repository.save_ban(ban)

    def record_late_cancellation(
        self,
        student_account_id: str,
        booking_id: str,
        occurred_at: datetime,
    ) -> tuple[Strike, BookingBan | None]:
        """
        Record one late-cancellation strike and create a ban when the limit is reached.

        student_account_id and booking_id identify the conduct event, while
        occurred_at supplies the strike time. The created Strike and optional
        BookingBan are returned.
        """
        return self._record_strike(
            student_account_id,
            StrikeType.LATE_CANCELLATION,
            occurred_at,
            self.late_cancellation_reason(booking_id),
        )

    def record_no_show(
        self,
        student_account_id: str,
        booking_id: str,
        occurred_at: datetime,
    ) -> tuple[Strike, BookingBan | None]:
        """
        Record one no-show strike and create a ban when the limit is reached.

        student_account_id and booking_id identify the conduct event, while
        occurred_at supplies the strike time. The created Strike and optional
        BookingBan are returned.
        """
        return self._record_strike(
            student_account_id,
            StrikeType.NO_SHOW,
            occurred_at,
            self.no_show_reason(booking_id),
        )

    def revert_no_show(
        self,
        student_account_id: str,
        booking_id: str,
        today: date,
    ) -> tuple[list[Strike], list[BookingBan]]:
        """
        Remove the no-show strike and any ban that no longer has three strikes behind it.

        student_account_id and booking_id identify the no-show correction. today
        is used to recalculate the active strike window. Removed strikes and
        bans are returned.
        """
        removed_strikes = self.strike_repository.remove_matching_strikes(
            student_account_id,
            StrikeType.NO_SHOW,
            self.no_show_reason(booking_id),
        )
        removed_bans: list[BookingBan] = []
        if removed_strikes and self.current_strike_count(student_account_id, today) < STRIKE_LIMIT:
            removed_bans = self.strike_repository.remove_active_bans_for_student(student_account_id)
        return removed_strikes, removed_bans

    def current_strike_count(self, student_account_id: str, today: date) -> int:
        """
        Return strike count after the most recent expired ban, if any.

        Expired bans reset the effective strike window so a student is not
        indefinitely punished after serving a previous ban.
        """
        expired_bans = [
            ban
            for ban in self.list_bans(student_account_id)
            if ban.status == BanStatus.EXPIRED or today > ban.end_date
        ]
        reset_after = max((ban.end_date for ban in expired_bans), default=None)
        strikes = self.list_strikes(student_account_id)
        if reset_after:
            # After a ban has ended, only newer strikes count toward the next
            # three-strike window.
            strikes = [strike for strike in strikes if strike.occurred_at.date() > reset_after]
        return len(strikes)

    def _record_strike(
        self,
        student_account_id: str,
        strike_type: StrikeType,
        occurred_at: datetime,
        reason: str,
    ) -> tuple[Strike, BookingBan | None]:
        """
        Record one conduct strike and create a ban when the conduct limit is reached.

        student_account_id, strike_type, occurred_at, and reason define the new
        strike row. The created Strike and optional BookingBan are returned.
        """
        strike = Strike(
            strike_id=StrikeRepository.new_strike_id(),
            student_account_id=student_account_id,
            strike_type=strike_type,
            occurred_at=occurred_at,
            reason=reason,
        )
        self.strike_repository.add_strike(strike)
        ban = None
        if self.current_strike_count(student_account_id, occurred_at.date()) >= STRIKE_LIMIT:
            # The ban starts on the date of the strike that reaches the limit,
            # matching the rule that three conduct strikes trigger a 3-month ban.
            ban = BookingBan(
                ban_id=StrikeRepository.new_ban_id(),
                student_account_id=student_account_id,
                start_date=occurred_at.date(),
                end_date=(occurred_at + timedelta(days=BAN_DAYS)).date(),
                status=BanStatus.ACTIVE,
                reason="Three conduct strikes",
            )
            self.strike_repository.save_ban(ban)
        return strike, ban

    @staticmethod
    def late_cancellation_reason(booking_id: str) -> str:
        """
        Return the stored reason for a late-cancellation strike.

        booking_id is included in the returned reason so strike rows can be
        matched back to the booking.
        """
        return f"Late cancellation for booking {booking_id}"

    @staticmethod
    def no_show_reason(booking_id: str) -> str:
        """
        Return the stored reason for a no-show strike.

        booking_id is included in the returned reason so no-show corrections can
        find the matching strike.
        """
        return f"No-show for booking {booking_id}"
