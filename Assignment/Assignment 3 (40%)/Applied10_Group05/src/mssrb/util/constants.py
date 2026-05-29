"""
Define shared MSSRB constants used by services, validators, and seed data.

Constants capture fixed requirement values such as room prices, package rules,
promo rules, booking limits, strike limits, and demo credentials. Keeping these
values central prevents controllers and boundaries from duplicating business
rules.
"""

from datetime import timedelta
from decimal import Decimal

from mssrb.entity.enums import BookingStatus, RoomType

APP_NAME = "Monash Smart Study Room Booking System"
CURRENCY = "AUD"
DAYS_PER_WEEK = 7
HOURS_PER_DAY = 24
MINUTES_PER_HOUR = 60
SECONDS_PER_HOUR = MINUTES_PER_HOUR * 60

# Student balances and top-ups are internal MSSRB ledger values only.
DEFAULT_STUDENT_BALANCE = Decimal("1000.00")
TOP_UP_MAX = Decimal("1000.00")

# Account input rules confirmed or documented in the requirement baseline.
STUDENT_ID_DIGITS = 8
PASSWORD_MIN_LENGTH = 8

# The confirmed package is a fixed AUD 100 purchase for 12 small-room hours.
PACKAGE_PRICE = Decimal("100.00")
PACKAGE_HOURS = Decimal("12.0")
PROMO_CODE_NEWBIE20 = "NEWBIE20"
PROMO_NEWBIE20_DISCOUNT_RATE = Decimal("0.20")

# The additional equipment bundle uses a deposit that is not discounted by
# promo codes and is not paid with package hours.
EQUIPMENT_BUNDLE_NAME = "Additional Equipment Bundle"
EQUIPMENT_BUNDLE_DESCRIPTION = "monitor, projector, whiteboard"
EQUIPMENT_DEPOSIT = Decimal("100.00")

# Core booking and conduct limits from the current requirement baseline.
BOOKING_WINDOW_DAYS = 21
BOOKING_DURATION_INCREMENT_HOURS = Decimal("0.5")
ACTIVE_FUTURE_BOOKING_LIMIT = 3
STRIKE_LIMIT = 3
BAN_DAYS = 90
CHECK_IN_CLOSE_BUFFER = timedelta(minutes=15)

# Seed passwords are project demo values. They still satisfy the central
# password validator used for real registration.
SEED_STUDENT_PASSWORD = "Student123!"
SEED_ADMIN_PASSWORD = "Admin1234!"

# Room prices are fixed by room type and are not editable by admin users.
ROOM_TYPE_PRICES = {
    RoomType.SMALL: Decimal("10.00"),
    RoomType.MEDIUM: Decimal("40.00"),
    RoomType.LARGE: Decimal("80.00"),
}

# Capacity rules are type-level constraints, not user-editable room settings.
ROOM_TYPE_CAPACITY = {
    RoomType.SMALL: (1, 2),
    RoomType.MEDIUM: (3, 6),
    RoomType.LARGE: (5, 10),
}

# Standard equipment descriptions may be updated, but the system does not track
# equipment inventory quantities.
ROOM_TYPE_STANDARD_EQUIPMENT = {
    RoomType.SMALL: "1 table and 2 chairs",
    RoomType.MEDIUM: "1 big table, 6 chairs, 1 wall whiteboard",
    RoomType.LARGE: "1 meeting room table, 10 chairs, 1 built-in projector",
}

# Duration rules are separated from prices so validation and payment calculation
# stay clear.
ROOM_TYPE_MIN_DURATION_HOURS = {
    RoomType.SMALL: Decimal("1.0"),
    RoomType.MEDIUM: Decimal("2.0"),
    RoomType.LARGE: Decimal("2.0"),
}

ROOM_TYPE_ADVANCE_HOURS = {
    RoomType.SMALL: Decimal("0.0"),
    RoomType.MEDIUM: Decimal("3.0"),
    RoomType.LARGE: Decimal("24.0"),
}

ROOM_TYPE_LATE_CANCEL_HOURS = {
    RoomType.SMALL: Decimal("0.5"),
    RoomType.MEDIUM: Decimal("3.0"),
    # Large rooms keep the 24-hour advance-booking rule, but late cancellation
    # is assessed separately at 4 hours before the booking start time.
    RoomType.LARGE: Decimal("4.0"),
}

ROOM_TYPE_LATE_CANCEL_REFUND_RATE = {
    RoomType.SMALL: Decimal("0.50"),
    RoomType.MEDIUM: Decimal("0.50"),
    RoomType.LARGE: Decimal("0.30"),
}

# No-show penalties use room-type refund rates. No-show and late-cancellation
# strikes share the same three-strike ban threshold.
ROOM_TYPE_NO_SHOW_REFUND_RATE = {
    RoomType.SMALL: Decimal("0.20"),
    RoomType.MEDIUM: Decimal("0.00"),
    RoomType.LARGE: Decimal("0.00"),
}

ACTIVE_BOOKING_STATUSES = {BookingStatus.CONFIRMED, BookingStatus.CHECKED_IN}
