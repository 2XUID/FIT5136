"""
Define the additional-equipment bundle concept used by MSSRB.

The project models one bundle with a deposit. It deliberately does not manage
inventory quantities because equipment stock management is outside confirmed
scope.
"""

from dataclasses import dataclass
from decimal import Decimal

from mssrb.util.constants import EQUIPMENT_BUNDLE_DESCRIPTION, EQUIPMENT_BUNDLE_NAME, EQUIPMENT_DEPOSIT


@dataclass(frozen=True)
class EquipmentBundle:
    """Represent the fixed additional-equipment offer and deposit amount."""

    name: str = EQUIPMENT_BUNDLE_NAME
    description: str = EQUIPMENT_BUNDLE_DESCRIPTION
    deposit_amount: Decimal = EQUIPMENT_DEPOSIT
