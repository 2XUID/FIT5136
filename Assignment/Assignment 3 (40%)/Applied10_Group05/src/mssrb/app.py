"""
Wire MSSRB repositories, services, and controllers into an application context.

This module is the composition root for the terminal application and tests. It
keeps dependency construction in one place so boundary classes can receive a
ready context without creating services themselves.
"""

from dataclasses import dataclass
from pathlib import Path

from mssrb.controller.admin_controller import AdminController
from mssrb.controller.auth_controller import AuthController
from mssrb.controller.booking_controller import BookingController
from mssrb.controller.funds_controller import FundsController
from mssrb.controller.room_controller import RoomController
from mssrb.controller.student_controller import StudentController
from mssrb.repository.account_repository import AccountRepository
from mssrb.repository.booking_repository import BookingRepository
from mssrb.repository.deposit_repository import DepositRepository
from mssrb.repository.package_repository import PackageRepository
from mssrb.repository.promo_repository import PromoRepository
from mssrb.repository.room_repository import RoomRepository
from mssrb.repository.strike_repository import StrikeRepository
from mssrb.repository.transaction_repository import TransactionRepository
from mssrb.service.admin_service import AdminService
from mssrb.service.auth_service import AuthService
from mssrb.service.booking_service import BookingService
from mssrb.service.cancellation_service import CancellationService
from mssrb.service.checkout_service import CheckoutService
from mssrb.service.conduct_service import ConductService
from mssrb.service.funds_service import FundsService
from mssrb.service.package_service import PackageService
from mssrb.service.room_service import RoomService
from mssrb.service.seed_service import SeedService
from mssrb.util.clock import Clock


@dataclass
class AppContext:
    """
    Group controllers and seed service needed by terminal menus and tests.

    The context keeps menu code focused on input/output while controllers and
    services enforce business behaviour.
    """

    auth_controller: AuthController
    student_controller: StudentController
    admin_controller: AdminController
    room_controller: RoomController
    booking_controller: BookingController
    funds_controller: FundsController
    seed_service: SeedService


def build_app_context(data_dir: Path, clock: Clock | None = None, include_demo_activity: bool = True) -> AppContext:
    """
    Build the MSSRB object graph around CSV repositories in the chosen data directory.

    Tests can pass FixedClock and disable demo activity for deterministic
    scenarios. The terminal app uses the real clock and demo seed data.
    """
    clock = clock or Clock()
    # Repositories are shared between services so each workflow sees the same
    # CSV-backed state for accounts, bookings, rooms, and ledger records.
    account_repository = AccountRepository(data_dir)
    room_repository = RoomRepository(data_dir)
    booking_repository = BookingRepository(data_dir)
    transaction_repository = TransactionRepository(data_dir)
    package_repository = PackageRepository(data_dir)
    promo_repository = PromoRepository(data_dir)
    deposit_repository = DepositRepository(data_dir)
    strike_repository = StrikeRepository(data_dir)

    seed_service = SeedService(data_dir, clock)
    seed_service.ensure_seed_data(include_demo_activity=include_demo_activity)

    # Services own business rules; controllers below remain thin orchestration
    # wrappers for boundary code and tests.
    auth_service = AuthService(account_repository, clock)
    funds_service = FundsService(account_repository, transaction_repository, clock)
    package_service = PackageService(package_repository, funds_service, clock)
    room_service = RoomService(room_repository, booking_repository, clock)
    conduct_service = ConductService(strike_repository)
    checkout_service = CheckoutService()
    booking_service = BookingService(
        booking_repository,
        deposit_repository,
        promo_repository,
        conduct_service,
        room_service,
        funds_service,
        package_service,
        checkout_service,
        clock,
    )
    cancellation_service = CancellationService(
        booking_repository,
        deposit_repository,
        conduct_service,
        room_service,
        funds_service,
        package_service,
        clock,
    )
    admin_service = AdminService(
        booking_repository,
        deposit_repository,
        room_service,
        funds_service,
        package_service,
        conduct_service,
        clock,
    )

    return AppContext(
        auth_controller=AuthController(auth_service),
        student_controller=StudentController(
            auth_service,
            funds_service,
            package_service,
            booking_service,
            cancellation_service,
        ),
        admin_controller=AdminController(admin_service),
        room_controller=RoomController(room_service),
        booking_controller=BookingController(booking_service, cancellation_service),
        funds_controller=FundsController(funds_service, package_service),
        seed_service=seed_service,
    )
