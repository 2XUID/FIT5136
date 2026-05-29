"""
Calculate checkout quotes for MSSRB booking requests.

This module contains payment composition only. It does not write bookings,
deduct balances, consume packages, or hold deposits.
"""

from dataclasses import dataclass
from decimal import Decimal

from mssrb.entity.enums import RoomType
from mssrb.entity.package import PackageUsage
from mssrb.entity.room import Room
from mssrb.util.constants import (
    EQUIPMENT_DEPOSIT,
    PROMO_CODE_NEWBIE20,
    PROMO_NEWBIE20_DISCOUNT_RATE,
)
from mssrb.util.money import money


@dataclass(frozen=True)
class CheckoutQuote:
    """
    Represent the student's review-screen quote before confirmation.

    The quote separates room charge, package value, promo discount, equipment
    deposit, and final amount due so the terminal UI can explain the payment
    mix without mutating any persisted records.
    """

    student_account_id: str
    room: Room
    duration_hours: Decimal
    room_charge: Decimal
    package_hours_applied: Decimal
    package_value_applied: Decimal
    promo_code: str
    promo_discount: Decimal
    equipment_requested: bool
    equipment_deposit: Decimal
    final_room_payment: Decimal
    total_due: Decimal
    package_usages: tuple[PackageUsage, ...] = ()


class CheckoutService:
    """
    Calculate room payment, package, promo, and deposit totals.

    Business eligibility checks run in BookingService before this service is
    called, keeping calculation deterministic and side-effect free.
    """

    def calculate_quote(
        self,
        student_account_id: str,
        room: Room,
        duration_hours: Decimal,
        available_package_hours: Decimal,
        use_package: bool,
        promo_code: str,
        promo_eligible: bool,
        equipment_requested: bool,
        package_usages: tuple[PackageUsage, ...] = (),
    ) -> CheckoutQuote:
        """
        Return a checkout quote for the supplied room, duration, and options.

        Package value can reduce small-room charges only. NEWBIE20 discounts the
        remaining eligible room charge and never applies to the equipment deposit.
        The returned CheckoutQuote is calculation-only and does not write CSV
        data or mutate balances.
        """
        room_charge = money(room.hourly_rate * duration_hours)
        package_hours_applied = Decimal("0.0")
        package_value_applied = Decimal("0.00")
        if use_package:
            if room.room_type != RoomType.SMALL:
                # Service-level validation normally rejects this path. Keeping
                # the calculation defensive prevents accidental package value on
                # medium or large rooms if called directly.
                package_hours_applied = Decimal("0.0")
            else:
                package_hours_applied = min(duration_hours, available_package_hours)
                package_value_applied = money(room.hourly_rate * package_hours_applied)

        remaining_charge = money(room_charge - package_value_applied)
        normalized_promo = promo_code.strip().upper()
        promo_discount = Decimal("0.00")
        if normalized_promo == PROMO_CODE_NEWBIE20 and promo_eligible:
            promo_discount = money(remaining_charge * PROMO_NEWBIE20_DISCOUNT_RATE)
        final_room_payment = money(remaining_charge - promo_discount)
        deposit = money(EQUIPMENT_DEPOSIT if equipment_requested else Decimal("0.00"))
        return CheckoutQuote(
            student_account_id=student_account_id,
            room=room,
            duration_hours=duration_hours,
            room_charge=room_charge,
            package_hours_applied=package_hours_applied,
            package_value_applied=package_value_applied,
            promo_code=normalized_promo if normalized_promo else "",
            promo_discount=promo_discount,
            equipment_requested=equipment_requested,
            equipment_deposit=deposit,
            final_room_payment=final_room_payment,
            total_due=money(final_room_payment + deposit),
            package_usages=package_usages,
        )
