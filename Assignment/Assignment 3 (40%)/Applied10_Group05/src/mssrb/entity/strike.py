"""
Define cancellation-strike records for MSSRB students.

Late-cancellation and no-show strikes both count toward temporary booking bans.
"""

from dataclasses import dataclass
from datetime import datetime

from mssrb.entity.enums import StrikeType


@dataclass
class Strike:
    """
    Represent one student strike event.

    Three active conduct strikes trigger a temporary booking ban through
    ConductService.
    """

    strike_id: str
    student_account_id: str
    strike_type: StrikeType
    occurred_at: datetime
    reason: str
