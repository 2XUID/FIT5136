"""Cover terminal boundary branches with scripted renderer input."""

from datetime import date, time
from decimal import Decimal
from io import StringIO
from types import SimpleNamespace
from unittest.mock import patch

from test_utils import MSSRBTestCase

from mssrb.boundary.admin_menu import AdminMenu
from mssrb.boundary.student_menu import StudentMenu
from mssrb.boundary.terminal_app import TerminalApp
from mssrb.entity.ban import BookingBan
from mssrb.entity.booking import Booking
from mssrb.entity.enums import BanStatus, BookingStatus, RoomType, StrikeType
from mssrb.entity.room import Room
from mssrb.entity.strike import Strike
from mssrb.entity.time_slot import TimeSlot
from mssrb.repository.booking_repository import BookingRepository
from mssrb.util.exceptions import NotFoundError, ValidationError


class ScriptedRenderer:
    """Small renderer test double for deterministic terminal boundary tests."""

    def __init__(
        self,
        choices=None,
        options=None,
        yes_no=None,
        prompt_values=None,
        secrets=None,
    ) -> None:
        """
        Store scripted inputs and captured feedback for boundary tests.

        Each optional list supplies values returned by the matching renderer
        method.
        """
        # Separate queues let one test drive several menu prompts in order.
        self.choices = list(choices or [])
        self.option_values = list(options or [])
        self.yes_no_values = list(yes_no or [])
        self.prompt_values = list(prompt_values or [])
        self.secrets = list(secrets or [])
        self.errors: list[str] = []
        self.successes: list[str] = []

    def _pop(self, values, default=None):
        """
        Return the next scripted value or the default when the list is empty.
        """
        if values:
            return values.pop(0)
        return default

    def title(self, text: str) -> None:
        """
        Print a scripted title marker for captured output assertions.
        """
        print(f"TITLE:{text}")

    def options(self, options: list[str]) -> None:
        """
        Print option labels in one line for captured output assertions.
        """
        print("|".join(options))

    def choice(self, prompt: str = "Choose an option: ") -> str:
        """
        Return the next scripted visible choice.
        """
        return self._pop(self.choices, "")

    def choice_or_back(self, prompt: str) -> str | None:
        """
        Return the next scripted visible choice or None for back.
        """
        return self._pop(self.choices, None)

    def secret_or_back(self, prompt: str) -> str | None:
        """
        Return the next scripted secret value or None for back.
        """
        return self._pop(self.secrets, None)

    def prompt_value(self, prompt: str, parser):
        """
        Return the next scripted parsed value, raising scripted exceptions.
        """
        value = self._pop(self.prompt_values, None)
        if value is None:
            return None
        # Some boundary tests inject exceptions here to reach retry/error paths.
        if isinstance(value, BaseException):
            raise value
        return value

    def prompt_secret(self, prompt: str, parser):
        """
        Return the next scripted secret prompt value.
        """
        value = self._pop(self.secrets, None)
        if value is None:
            return None
        return value

    def option(self, max_option: int, prompt: str = "Choose an option"):
        """
        Return the next scripted numbered menu option.
        """
        return self._pop(self.option_values, None)

    def yes_no_or_back(self, prompt: str):
        """
        Return the next scripted yes/no/back response.
        """
        return self._pop(self.yes_no_values, None)

    def pause(self) -> None:
        """
        Print a pause marker instead of waiting for keyboard input.
        """
        print("PAUSE")

    def error(self, message: str) -> None:
        """
        Capture and print an error message for assertions.
        """
        self.errors.append(message)
        print(f"ERROR:{message}")

    def success(self, message: str) -> None:
        """
        Capture and print a success message for assertions.
        """
        self.successes.append(message)
        print(f"SUCCESS:{message}")


class BoundaryFlowTests(MSSRBTestCase):
    """Exercise boundary branches while asserting visible output or state."""

    def capture(self, callback):
        """Run a callback while capturing stdout."""
        with patch("sys.stdout", new=StringIO()) as output:
            result = callback()
        return result, output.getvalue()

    def test_terminal_run_dispatch_invalid_and_exception_paths(self):
        """Ensure the public menu dispatches every option and handles errors."""
        app = TerminalApp(self.data_dir)
        renderer = ScriptedRenderer(choices=["1", "2", "3", "4", "bad", "5"])
        app.renderer = renderer
        calls = []
        app._login = lambda: calls.append("login")
        app._register = lambda: calls.append("register")
        app._browse_rooms = lambda: calls.append("browse")
        app._reset_demo_data = lambda: calls.append("reset")

        _, output = self.capture(app.run)

        self.assertEqual(calls, ["login", "register", "browse", "reset"])
        self.assertIn("Goodbye.", output)
        self.assertIn("Invalid menu option.", renderer.errors)

        app = TerminalApp(self.data_dir)
        renderer = ScriptedRenderer(choices=["1", "5"])
        app.renderer = renderer
        app._login = lambda: (_ for _ in ()).throw(ValidationError("boom"))
        self.capture(app.run)
        self.assertIn("boom", renderer.errors)

    def test_terminal_login_register_reset_and_public_browse_paths(self):
        """Cover login, registration, reset confirmation, and public room browsing."""
        app = TerminalApp(self.data_dir)
        app.renderer = ScriptedRenderer(choices=[None])
        self.capture(app._login)

        app.renderer = ScriptedRenderer(choices=["student1@student.monash.edu"], secrets=[None])
        self.capture(app._login)

        app.renderer = ScriptedRenderer(
            choices=["student1@student.monash.edu", "student1@student.monash.edu"],
            secrets=["wrong", "Student123!"],
            options=[1],
        )
        with patch("mssrb.boundary.terminal_app.StudentMenu.run", lambda _self, _account: None):
            self.capture(app._login)
        self.assertTrue(any("Invalid email" in error for error in app.renderer.errors))

        app.renderer = ScriptedRenderer(
            choices=["admin@monash.edu"],
            secrets=["Admin1234!"],
        )
        with patch("mssrb.boundary.terminal_app.AdminMenu.run", lambda _self, _account: None):
            self.capture(app._login)

        app.renderer = ScriptedRenderer(prompt_values=[None])
        self.capture(app._register)
        app.renderer = ScriptedRenderer(
            prompt_values=["New", "Student", "12345678", "new@student.monash.edu", "0499000000"],
            secrets=["Student123"],
        )
        self.capture(app._register)
        self.assertIn("Student registered", app.renderer.successes[0])

        app.renderer = ScriptedRenderer(choices=[None])
        self.assertFalse(app._confirm_admin_credentials("Test"))
        app.renderer = ScriptedRenderer(choices=["student1@student.monash.edu"], secrets=["Student123!"])
        self.assertFalse(app._confirm_admin_credentials("Test"))
        app.renderer = ScriptedRenderer(choices=["admin@monash.edu"], secrets=["wrong"])
        self.assertFalse(app._confirm_admin_credentials("Test"))
        app.renderer = ScriptedRenderer(choices=["admin@monash.edu"], secrets=["Admin1234!"])
        self.assertTrue(app._confirm_admin_credentials("Test"))

        app.renderer = ScriptedRenderer(choices=["admin@monash.edu"], secrets=["Admin1234!"], yes_no=[False])
        self.capture(app._reset_demo_data)
        app.renderer = ScriptedRenderer(choices=["admin@monash.edu"], secrets=["Admin1234!"], yes_no=[True])
        self.capture(app._reset_demo_data)
        self.assertIn("Demo CSV data reset.", app.renderer.successes)

        app.renderer = ScriptedRenderer(options=[1, 1, 4])
        _, output = self.capture(app._browse_rooms)
        self.assertIn("Room Details", output)

        app.renderer = ScriptedRenderer(
            choices=["SMALL", "1", "Learning", "Clayton", "2026-05-02"],
            prompt_values=[time(9, 0), Decimal("1.0")],
            options=[4, 4],
        )
        _, output = self.capture(app._browse_rooms)
        self.assertIn("AVAILABLE", output)

        app.renderer = ScriptedRenderer(options=[2, 3])
        self.capture(app._browse_rooms)

    def test_terminal_registration_parsers_and_filter_back_paths(self):
        """Cover registration parser duplicates and public filter return branches."""
        app = TerminalApp(self.data_dir)
        self.assertEqual(app._parse_required_text(" Ava ", "Name"), "Ava")
        self.assertEqual(app._parse_new_student_id("12345678"), "12345678")
        self.assertEqual(app._parse_new_student_email("unique@student.monash.edu"), "unique@student.monash.edu")
        with self.assertRaisesRegex(ValidationError, "Student ID already exists"):
            app._parse_new_student_id("10000001")
        with self.assertRaisesRegex(ValidationError, "Student email already exists"):
            app._parse_new_student_email("student1@student.monash.edu")
        self.assertEqual(app._parse_registration_password("Student123"), "Student123")

        app.renderer = ScriptedRenderer(choices=[None])
        self.assertIsNone(app._collect_room_filters())
        app.renderer = ScriptedRenderer(choices=["", None])
        self.assertIsNone(app._collect_room_filters())
        app.renderer = ScriptedRenderer(choices=["", "", None])
        self.assertIsNone(app._collect_room_filters())
        app.renderer = ScriptedRenderer(choices=["", "", "", None])
        self.assertIsNone(app._collect_room_filters())
        app.renderer = ScriptedRenderer(choices=["", "", "", "", None])
        self.assertIsNone(app._collect_room_filters())
        app.renderer = ScriptedRenderer(choices=["bad", "", "", "", "", ""], options=[2])
        self.assertEqual(app._collect_room_filters(), {})
        self.assertTrue(app.renderer.errors)
        app.renderer = ScriptedRenderer(choices=["", "", "", "", "2026-05-02"], prompt_values=[None])
        self.assertIsNone(app._collect_room_filters())
        app.renderer = ScriptedRenderer(
            choices=["", "", "", "", "2026-05-02"],
            prompt_values=[time(9, 0), None],
        )
        self.assertIsNone(app._collect_room_filters())
        app.renderer = ScriptedRenderer(choices=["", "", "", "", ""], options=[None])
        self.assertIsNone(app._collect_room_filters())

        room_controller = app.context.room_controller
        app.context.room_controller = SimpleNamespace(room_details=lambda _room_id: (_ for _ in ()).throw(NotFoundError()))
        self.assertEqual(app._opening_hours_label("missing"), "No opening hours recorded")
        app.context.room_controller = room_controller

    def test_terminal_register_retry_back_and_empty_public_browse_paths(self):
        """Cover registration back points, retry-on-error, and public browse empty/clear paths."""
        for renderer in (
            ScriptedRenderer(prompt_values=[None]),
            ScriptedRenderer(prompt_values=["First", None]),
            ScriptedRenderer(prompt_values=["First", "Last", None]),
            ScriptedRenderer(prompt_values=["First", "Last", "12345678", None]),
            ScriptedRenderer(prompt_values=["First", "Last", "12345678", "x@student.monash.edu"], secrets=[None]),
            ScriptedRenderer(
                prompt_values=["First", "Last", "12345678", "x@student.monash.edu", None],
                secrets=["Student123"],
            ),
        ):
            app = TerminalApp(self.data_dir)
            app.renderer = renderer
            self.capture(app._register)

        app = TerminalApp(self.data_dir)
        app.renderer = ScriptedRenderer(
            prompt_values=[
                "First",
                "Last",
                "10000001",
                "student1@student.monash.edu",
                "0499000000",
                "First",
                "Last",
                "12345678",
                "retry@student.monash.edu",
                "0499000000",
            ],
            secrets=["Student123", "Student123"],
            options=[1],
        )
        self.capture(app._register)
        self.assertIn("Student registered", app.renderer.successes[0])

        app = TerminalApp(self.data_dir)
        app.renderer = ScriptedRenderer(
            prompt_values=["First", "Last", "22222222", "back@student.monash.edu", "0499000000"],
            secrets=["Student123"],
            options=[2],
        )
        original_register = app.context.auth_controller.register_student
        app.context.auth_controller.register_student = lambda *_args: (
            _ for _ in ()
        ).throw(ValidationError("registration failed"))
        self.capture(app._register)
        app.context.auth_controller.register_student = original_register
        self.assertIn("registration failed", app.renderer.errors)

        app.renderer = ScriptedRenderer(choices=["admin@monash.edu"], secrets=[None])
        self.assertFalse(app._confirm_admin_credentials("Test"))

        app.context.room_controller.search_rooms = lambda **_kwargs: []
        app.renderer = ScriptedRenderer(options=[1, 2, 3])
        _, output = self.capture(app._browse_rooms)
        self.assertIn("No suitable rooms", output)

    def test_student_run_dispatch_profile_edit_and_history_paths(self):
        """Ensure student menu dispatches actions and profile/history branches print status."""
        student = self.login_student1()
        menu = StudentMenu(self.context, ScriptedRenderer(choices=["x", "7"]))
        self.capture(lambda: menu.run(student))
        self.assertIn("Invalid menu option.", menu.renderer.errors)

        menu = StudentMenu(self.context, ScriptedRenderer(choices=["7"]))
        _, output = self.capture(lambda: menu.run(student))
        self.assertNotIn("Booking access: BANNED", output)

        menu = StudentMenu(self.context, ScriptedRenderer(choices=[str(i) for i in range(1, 8)]))
        calls = []
        menu._profile = lambda s: calls.append("profile") or s
        menu._browse_rooms = lambda s: calls.append("browse")
        menu._make_booking = lambda s: calls.append("make")
        menu._print_bookings = lambda s: calls.append("bookings")
        menu._cancel_booking = lambda s: calls.append("cancel")
        menu._wallet = lambda s: calls.append("wallet")
        self.capture(lambda: menu.run(student))
        self.assertEqual(calls, ["profile", "browse", "make", "bookings", "cancel", "wallet"])

        menu = StudentMenu(self.context, ScriptedRenderer())
        menu._room_browser = lambda _student, booking_mode: calls.append(f"browser-{booking_mode}")
        menu._browse_rooms(student)
        menu._make_booking(student)
        self.assertIn("browser-False", calls)
        self.assertIn("browser-True", calls)

        menu = StudentMenu(self.context, ScriptedRenderer(choices=["1", "7"]))
        menu._profile = lambda _student: (_ for _ in ()).throw(ValidationError("profile failed"))
        self.capture(lambda: menu.run(student))
        self.assertIn("profile failed", menu.renderer.errors)

        menu = StudentMenu(self.context, ScriptedRenderer(options=[3, 2]))
        profile, output = self.capture(lambda: menu._profile(student))
        self.assertEqual(profile.account_id, student.account_id)
        self.assertIn("| Field", output)
        self.assertIn("Booking status", output)
        self.assertIn("ACTIVE", output)

        self.context.seed_service.reset_data(include_demo_activity=True)
        banned = self.context.auth_controller.login("student2@student.monash.edu", "Student123!")
        banned_until = self.context.student_controller.bans(banned.account_id)[0].end_date.isoformat()
        menu = StudentMenu(self.context, ScriptedRenderer(choices=["7"]))
        _, output = self.capture(lambda: menu.run(banned))
        self.assertIn(f"Booking access: BANNED until {banned_until}.", output)

        menu = StudentMenu(self.context, ScriptedRenderer(options=[3, 2]))
        _, output = self.capture(lambda: menu._profile(banned))
        self.assertIn("BANNED until", output)
        self.assertIn("Ban status", output)
        self.assertIn("Ban reason", output)
        self.assertIn("Demo 3-strike booking ban", output)
        self.assertIn("Ban expires", output)
        self.assertIn(f"{banned_until}", output)
        self.assertIn("Booking access reactivates", output)

        menu = StudentMenu(self.context, ScriptedRenderer(options=[1, 2]))
        menu._edit_phone = lambda profile: profile
        self.capture(lambda: menu._profile(banned))

        menu = StudentMenu(self.context, ScriptedRenderer(prompt_values=[None]))
        self.assertEqual(menu._edit_phone(student).phone, student.phone)
        menu = StudentMenu(self.context, ScriptedRenderer(prompt_values=[student.phone]))
        _, output = self.capture(lambda: menu._edit_phone(student))
        self.assertIn("unchanged", output)
        menu = StudentMenu(self.context, ScriptedRenderer(prompt_values=["0499111222"], yes_no=[False]))
        _, output = self.capture(lambda: menu._edit_phone(student))
        self.assertIn("cancelled", output)
        menu = StudentMenu(self.context, ScriptedRenderer(prompt_values=["0499111222"], yes_no=[True]))
        updated = menu._edit_phone(student)
        self.assertEqual(updated.phone, "0499111222")

        self.context.seed_service.reset_data(include_demo_activity=False)
        fresh_student = self.context.auth_controller.login("student1@student.monash.edu", "Student123!")
        menu = StudentMenu(self.context, ScriptedRenderer())
        _, output = self.capture(lambda: menu._print_bookings(fresh_student))
        self.assertIn("No bookings found.", output)

        self.context.seed_service.reset_data(include_demo_activity=True)
        student2 = self.context.auth_controller.login("student2@student.monash.edu", "Student123!")
        banned_until = self.context.student_controller.bans(student2.account_id)[0].end_date.isoformat()
        menu = StudentMenu(self.context, ScriptedRenderer())
        _, output = self.capture(lambda: menu._history(student2))
        self.assertIn("Money history", output)
        self.assertIn("Occurred at", output)
        self.assertIn("LATE_CANCELLATION", output)
        self.assertIn("Strike records", output)
        self.assertIn("Ban records", output)
        self.assertIn("ACTIVE", output)
        self.assertIn("Demo 3-strike booking ban", output)
        self.assertIn(f"Reactivates {banned_until}", output)

        self.context.seed_service.reset_data(include_demo_activity=False)
        student = self.login_student1()
        self.context.funds_controller.purchase_package(student.account_id)
        self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        menu = StudentMenu(self.context, ScriptedRenderer())
        _, output = self.capture(lambda: menu._history(student))
        self.assertIn("Booking ID", output)
        self.assertIn("Occurred at", output)
        self.assertIn("PACKAGE_PURCHASE", output)
        self.assertIn("Package ID", output)
        self.assertIn("Hours remaining", output)
        self.assertIn("ROOM-SMALL-1", output)

        wallet_calls = []
        menu = StudentMenu(
            self.context,
            ScriptedRenderer(options=[1, 2, 3, 4, 5, 6, 7]),
        )
        menu._add_funds = lambda s: wallet_calls.append("funds")
        menu._purchase_package = lambda s: wallet_calls.append("package")
        menu._print_money_history = lambda s: wallet_calls.append("money")
        menu._print_package_usage = lambda s: wallet_calls.append("packages")
        menu._print_conduct_history = lambda s: wallet_calls.append("conduct")
        menu._history = lambda s: wallet_calls.append("summary")
        _, output = self.capture(lambda: menu._wallet(student))
        self.assertEqual(
            wallet_calls,
            ["funds", "package", "money", "packages", "conduct", "summary"],
        )
        self.assertIn("Wallet & History", output)
        self.assertIn("Balance", output)
        self.assertIn("Small-room package hours", output)
        self.assertIn("View package usage", output)

        self.context.seed_service.reset_data(include_demo_activity=True)
        banned = self.context.auth_controller.login("student2@student.monash.edu", "Student123!")
        banned_until = self.context.student_controller.bans(banned.account_id)[0].end_date.isoformat()
        menu = StudentMenu(self.context, ScriptedRenderer(options=[7]))
        _, output = self.capture(lambda: menu._wallet(banned))
        self.assertIn("Booking status", output)
        self.assertIn(f"BANNED until {banned_until}", output)
        self.assertIn("Ban status", output)
        self.assertIn("Ban reason", output)
        self.assertIn("Demo 3-strike booking ban", output)
        self.assertIn("Booking access reactivates", output)
        self.assertIn(banned_until, output)
        self.assertNotIn("View bookings", output)

    def test_student_room_browser_filters_details_and_booking_paths(self):
        """Cover student room list controls, filters, details, and booking entry."""
        student = self.login_student1()
        room = self.context.room_controller.list_rooms()[0]
        menu = StudentMenu(self.context, ScriptedRenderer())
        real_results = menu._search_rooms(student, {"capacity": 1})
        self.assertTrue(real_results)

        long_room = Room(
            room_id="ROOM-WITH-A-VERY-LONG-ID",
            room_name="Long ID Room",
            building="Long Building",
            location="Long Location",
            room_type=RoomType.SMALL,
            capacity=1,
            standard_equipment="1 table and 2 chairs",
            characteristics="",
            active=True,
        )
        _, output = self.capture(lambda: menu._print_room_results([long_room], {}))
        self.assertIn("ROOM-WITH-A-V...", output)

        menu = StudentMenu(self.context, ScriptedRenderer(options=[2, 3]))
        menu._search_rooms = lambda _student, _filters: [room]
        menu._collect_room_filters = lambda: {"capacity": 1}
        self.capture(lambda: menu._room_browser(student, booking_mode=False))

        menu = StudentMenu(self.context, ScriptedRenderer(options=[3]))
        menu._search_rooms = lambda _student, _filters: []
        self.capture(lambda: menu._room_browser(student, booking_mode=False))

        visited = []
        menu = StudentMenu(self.context, ScriptedRenderer(options=[1]))
        menu._search_rooms = lambda _student, _filters: [room]
        menu._room_details = lambda _student, selected: visited.append(selected.room_id)
        self.capture(lambda: menu._room_browser(student, booking_mode=False))
        self.assertEqual(visited, [room.room_id])

        booked = []
        menu = StudentMenu(self.context, ScriptedRenderer(options=[1]))
        menu._search_rooms = lambda _student, _filters: [room]
        menu._booking_request_for_room = lambda _student, selected: booked.append(selected.room_id)
        self.capture(lambda: menu._room_browser(student, booking_mode=True))
        self.assertEqual(booked, [room.room_id])

        menu = StudentMenu(self.context, ScriptedRenderer(options=[2]))
        self.capture(lambda: menu._room_details(student, room))
        menu = StudentMenu(self.context, ScriptedRenderer(options=[1]))
        called = []
        menu._booking_request_for_room = lambda _student, _room: called.append(_room.room_id)
        self.capture(lambda: menu._room_details(student, room))
        self.assertEqual(called, [room.room_id])

    def test_student_filter_and_booking_request_collection_paths(self):
        """Cover student filter collection and booking request local validation branches."""
        room = self.context.room_controller.list_rooms()[0]

        menu = StudentMenu(self.context, ScriptedRenderer(choices=[None]))
        self.assertIsNone(menu._collect_room_filters())
        menu = StudentMenu(self.context, ScriptedRenderer(choices=["", None]))
        self.assertIsNone(menu._collect_room_filters())
        menu = StudentMenu(self.context, ScriptedRenderer(choices=["", "", None]))
        self.assertIsNone(menu._collect_room_filters())
        menu = StudentMenu(self.context, ScriptedRenderer(choices=["", "", "", None]))
        self.assertIsNone(menu._collect_room_filters())
        menu = StudentMenu(self.context, ScriptedRenderer(choices=["bad", "", "", "", ""], options=[3]))
        self.assertIsNone(menu._collect_room_filters())
        self.assertTrue(menu.renderer.errors)
        menu = StudentMenu(
            self.context,
            ScriptedRenderer(
                choices=["SMALL", "1", "Learning", "Clayton", "2026-05-02"],
                prompt_values=[time(9, 0), Decimal("1.0")],
                options=[1],
            ),
        )
        filters = menu._collect_room_filters()
        self.assertEqual(filters["room_type"], RoomType.SMALL)
        menu = StudentMenu(self.context, ScriptedRenderer(choices=["", "", "", "", "2026-05-02"], prompt_values=[None]))
        self.assertIsNone(menu._collect_room_filters())
        menu = StudentMenu(
            self.context,
            ScriptedRenderer(choices=["", "", "", "", "2026-05-02"], prompt_values=[time(9, 0), None]),
        )
        self.assertIsNone(menu._collect_room_filters())
        menu = StudentMenu(self.context, ScriptedRenderer(choices=["", "", "", "", ""], options=[None]))
        self.assertIsNone(menu._collect_room_filters())
        menu = StudentMenu(self.context, ScriptedRenderer(choices=["", "", "", "", ""], options=[2]))
        self.assertEqual(menu._collect_room_filters(), {})

        menu = StudentMenu(self.context, ScriptedRenderer(prompt_values=[None]))
        self.assertIsNone(menu._collect_booking_request(room))
        menu = StudentMenu(
            self.context,
            ScriptedRenderer(prompt_values=[date(2026, 4, 30)], options=[2]),
        )
        self.assertIsNone(menu._collect_booking_request(room))
        menu = StudentMenu(
            self.context,
            ScriptedRenderer(
                prompt_values=[date(2026, 4, 30), date(2026, 5, 2), time(9, 0), Decimal("1.0")],
                options=[1],
                yes_no=[True, False],
                choices=[""],
            ),
        )
        request = menu._collect_booking_request(room)
        self.assertEqual(request["slot"].date, date(2026, 5, 2))
        menu = StudentMenu(
            self.context,
            ScriptedRenderer(
                prompt_values=[date(2026, 5, 1), time(8, 0), Decimal("1.0")],
                options=[2],
            ),
        )
        self.assertIsNone(menu._collect_booking_request(room))
        self.assertIn("Booking must be in the future.", menu.renderer.errors)
        menu = StudentMenu(
            self.context,
            ScriptedRenderer(
                prompt_values=[date(2026, 5, 1), time(8, 0)],
                options=[2],
            ),
        )
        self.assertIsNone(menu._collect_booking_request(room))
        self.assertEqual(menu.renderer.errors, ["Booking must be in the future."])
        menu = StudentMenu(
            self.context,
            ScriptedRenderer(
                prompt_values=[
                    date(2026, 5, 1),
                    time(8, 0),
                    date(2026, 5, 2),
                    time(9, 0),
                    Decimal("1.0"),
                ],
                options=[1],
                yes_no=[False, False],
                choices=[""],
            ),
        )
        self.assertEqual(menu._collect_booking_request(room)["slot"].date, date(2026, 5, 2))
        for values in (
            [date(2026, 5, 2), None],
            [date(2026, 5, 2), time(9, 0), None],
        ):
            menu = StudentMenu(self.context, ScriptedRenderer(prompt_values=values))
            self.assertIsNone(menu._collect_booking_request(room))
        menu = StudentMenu(
            self.context,
            ScriptedRenderer(
                prompt_values=[date(2026, 5, 2), time(9, 0), Decimal("1.0")],
                yes_no=[None],
            ),
        )
        self.assertIsNone(menu._collect_booking_request(room))
        menu = StudentMenu(
            self.context,
            ScriptedRenderer(
                prompt_values=[date(2026, 5, 2), time(9, 0), Decimal("1.0")],
                yes_no=[True],
                choices=[None],
            ),
        )
        self.assertIsNone(menu._collect_booking_request(room))
        menu = StudentMenu(
            self.context,
            ScriptedRenderer(
                prompt_values=[date(2026, 5, 2), time(9, 0), Decimal("1.0")],
                yes_no=[True],
                choices=[""],
            ),
        )
        self.assertIsNone(menu._collect_booking_request(room))
        self.assertEqual(menu._parse_booking_duration("1.0", room), Decimal("1.0"))

        medium_room = next(
            item
            for item in self.context.room_controller.list_rooms()
            if item.room_type == RoomType.MEDIUM
        )
        menu = StudentMenu(
            self.context,
            ScriptedRenderer(
                prompt_values=[date(2026, 5, 2), time(13, 0), Decimal("2.0")],
                yes_no=[True, False, False],
                choices=[""],
            ),
        )
        request = menu._collect_booking_request(medium_room)
        self.assertIsNotNone(request)
        self.assertFalse(request["use_package"])
        self.assertIn("Package hours can only be used for small room bookings.", menu.renderer.errors)

    def test_student_checkout_cancellation_funds_and_package_paths(self):
        """Cover checkout review, cancellation messages, top-up retry, and package purchase."""
        student = self.login_student1()
        room = self.context.room_controller.list_rooms()[0]
        slot = TimeSlot(date(2026, 5, 2), time(9, 0), Decimal("1.0"))
        request = {"slot": slot, "use_package": False, "promo_code": "", "equipment_requested": False}

        menu = StudentMenu(self.context, ScriptedRenderer(options=[2]))
        menu._collect_booking_request = lambda _room: request
        _, output = self.capture(lambda: menu._booking_request_for_room(student, room))
        self.assertIn("Checkout cancelled", output)

        menu = StudentMenu(self.context, ScriptedRenderer(options=[1]))
        calls = {"count": 0}

        def collect_once(_room):
            """
            Return one booking request, then stop the retry loop.
            """
            calls["count"] += 1
            # None on the second call simulates the user backing out.
            return request if calls["count"] == 1 else None

        menu._collect_booking_request = collect_once
        self.capture(lambda: menu._booking_request_for_room(student, room))
        self.assertEqual(calls["count"], 2)

        menu = StudentMenu(self.context, ScriptedRenderer(options=[3]))
        menu._collect_booking_request = lambda _room: request
        self.capture(lambda: menu._booking_request_for_room(student, room))
        self.assertIn("Booking confirmed", menu.renderer.successes[0])

        menu = StudentMenu(self.context, ScriptedRenderer(options=[1, 2]))

        def collect_for_error(_room):
            """
            Return one booking request before an expected checkout error.
            """
            collect_for_error.count += 1
            return request if collect_for_error.count == 1 else None

        collect_for_error.count = 0
        menu._collect_booking_request = collect_for_error
        original_prepare = self.context.booking_controller.prepare_checkout
        self.context.booking_controller.prepare_checkout = lambda *_args: (_ for _ in ()).throw(ValidationError("bad"))
        self.capture(lambda: menu._booking_request_for_room(student, room))
        self.context.booking_controller.prepare_checkout = original_prepare
        self.assertIn("bad", menu.renderer.errors)

        menu = StudentMenu(self.context, ScriptedRenderer(options=[2]))
        menu._collect_booking_request = lambda _room: request
        self.context.booking_controller.prepare_checkout = lambda *_args: (
            _ for _ in ()
        ).throw(ValidationError("back bad"))
        self.capture(lambda: menu._booking_request_for_room(student, room))
        self.context.booking_controller.prepare_checkout = original_prepare
        self.assertIn("back bad", menu.renderer.errors)

        final_request = {
            "slot": TimeSlot(date(2026, 5, 4), time(10, 0), Decimal("1.0")),
            "use_package": False,
            "promo_code": "",
            "equipment_requested": False,
        }
        menu = StudentMenu(self.context, ScriptedRenderer(options=[3, 2]))
        menu._collect_booking_request = lambda _room: final_request
        original_confirm = self.context.booking_controller.confirm_booking
        self.context.booking_controller.confirm_booking = lambda *_args: (
            _ for _ in ()
        ).throw(ValidationError("final bad"))
        self.capture(lambda: menu._booking_request_for_room(student, room))
        self.context.booking_controller.confirm_booking = original_confirm
        self.assertIn("final bad", menu.renderer.errors)

        menu = StudentMenu(self.context, ScriptedRenderer(options=[3, 1]))
        confirm_calls = {"count": 0}

        def collect_for_confirm_retry(_room):
            """
            Return one final request before the confirm retry branch stops.
            """
            confirm_calls["count"] += 1
            return final_request if confirm_calls["count"] == 1 else None

        menu._collect_booking_request = collect_for_confirm_retry
        self.context.booking_controller.confirm_booking = lambda *_args: (
            _ for _ in ()
        ).throw(ValidationError("retry final bad"))
        self.capture(lambda: menu._booking_request_for_room(student, room))
        self.context.booking_controller.confirm_booking = original_confirm
        self.assertIn("retry final bad", menu.renderer.errors)

        menu = StudentMenu(self.context, ScriptedRenderer())
        original_list_cancellable = self.context.booking_controller.list_cancellable_bookings
        self.context.booking_controller.list_cancellable_bookings = lambda *_args: []
        _, output = self.capture(lambda: menu._cancel_booking(student))
        self.context.booking_controller.list_cancellable_bookings = original_list_cancellable
        self.assertIn("No upcoming confirmed bookings", output)

        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 3), time(10, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        menu = StudentMenu(self.context, ScriptedRenderer(options=[None]))
        self.capture(lambda: menu._cancel_booking(student))
        menu = StudentMenu(self.context, ScriptedRenderer(options=[2], yes_no=[True]))
        _, output = self.capture(lambda: menu._cancel_booking(student))
        self.assertIn(f"Cancelled booking {booking.booking_id}", output)

        self.context.seed_service.reset_data(include_demo_activity=True)
        student4 = self.context.auth_controller.login("student4@student.monash.edu", "Student123!")
        menu = StudentMenu(self.context, ScriptedRenderer(options=[3], yes_no=[True]))
        _, output = self.capture(lambda: menu._cancel_booking(student4))
        self.assertIn("Booking ban started", output)

        menu = StudentMenu(self.context, ScriptedRenderer(prompt_values=[None]))
        self.capture(lambda: menu._add_funds(self.login_student1()))
        menu = StudentMenu(self.context, ScriptedRenderer(prompt_values=[Decimal("0.00"), Decimal("10.00")], options=[1]))
        self.capture(lambda: menu._add_funds(self.login_student1()))
        self.assertTrue(menu.renderer.successes)
        menu = StudentMenu(self.context, ScriptedRenderer(prompt_values=[Decimal("0.00")], options=[2]))
        self.capture(lambda: menu._add_funds(self.login_student1()))

        menu = StudentMenu(self.context, ScriptedRenderer(yes_no=[False]))
        _, output = self.capture(lambda: menu._purchase_package(self.login_student1()))
        self.assertIn("Package purchase cancelled", output)
        menu = StudentMenu(self.context, ScriptedRenderer(yes_no=[True]))
        self.capture(lambda: menu._purchase_package(self.login_student1()))
        self.assertIn("Package purchased", menu.renderer.successes[0])

    def test_admin_run_dispatch_room_and_booking_display_paths(self):
        """Ensure admin menu dispatches all choices and display helpers handle empty/non-empty lists."""
        admin = self.login_admin()
        menu = AdminMenu(self.context, ScriptedRenderer(choices=["x", "11"]))
        self.capture(lambda: menu.run(admin))
        self.assertIn("Invalid menu option.", menu.renderer.errors)

        menu = AdminMenu(self.context, ScriptedRenderer(choices=[str(i) for i in range(1, 12)]))
        calls = []
        for name in (
            "_rooms",
            "_create_room",
            "_update_equipment",
            "_update_opening_hours",
            "_delete_room",
            "_bookings",
            "_check_in",
            "_check_out",
            "_mark_no_show",
            "_confirm_show",
        ):
            setattr(menu, name, lambda n=name: calls.append(n))
        self.capture(lambda: menu.run(admin))
        self.assertEqual(len(calls), 10)

        menu = AdminMenu(self.context, ScriptedRenderer(choices=["1", "11"]))
        menu._rooms = lambda: (_ for _ in ()).throw(ValidationError("rooms failed"))
        self.capture(lambda: menu.run(admin))
        self.assertIn("rooms failed", menu.renderer.errors)

        menu = AdminMenu(self.context, ScriptedRenderer())
        _, output = self.capture(menu._rooms)
        self.assertIn("ROOM-SMALL-1", output)
        menu.context.admin_controller.list_rooms = lambda: []
        _, output = self.capture(menu._rooms)
        self.assertIn("No active rooms", output)
        _, output = self.capture(menu._bookings)
        self.assertIn("No bookings found", output)

    def test_admin_create_update_delete_and_opening_time_paths(self):
        """Cover admin room mutation reviews, cancellation, retry, and parser branches."""
        room = self.context.room_controller.list_rooms()[0]
        values = {
            "room_name": "New Room",
            "building": "B",
            "location": "L",
            "room_type": RoomType.SMALL,
            "capacity": 1,
            "characteristics": "",
            "open_time": time(8, 0),
            "close_time": time(18, 0),
        }
        menu = AdminMenu(self.context, ScriptedRenderer(yes_no=[False]))
        menu._collect_room_details = lambda: None
        self.capture(menu._create_room)

        menu = AdminMenu(self.context, ScriptedRenderer(yes_no=[False]))
        menu._collect_room_details = lambda: values
        _, output = self.capture(menu._create_room)
        self.assertIn("Room creation cancelled", output)

        menu = AdminMenu(self.context, ScriptedRenderer(yes_no=[True]))
        menu._collect_room_details = lambda: values
        self.capture(menu._create_room)
        self.assertTrue(menu.renderer.successes)

        menu = AdminMenu(self.context, ScriptedRenderer(yes_no=[True], options=[1]))
        create_calls = {"count": 0}

        def collect_for_create_retry():
            """
            Return one room-create request before the retry branch stops.
            """
            create_calls["count"] += 1
            return values if create_calls["count"] == 1 else None

        menu._collect_room_details = collect_for_create_retry
        original_create = self.context.admin_controller.create_room
        self.context.admin_controller.create_room = lambda *_args: (_ for _ in ()).throw(ValidationError("create bad"))
        self.capture(menu._create_room)
        self.context.admin_controller.create_room = original_create
        self.assertIn("create bad", menu.renderer.errors)

        menu = AdminMenu(self.context, ScriptedRenderer(yes_no=[True], options=[2]))
        menu._collect_room_details = lambda: values
        self.context.admin_controller.create_room = lambda *_args: (
            _ for _ in ()
        ).throw(ValidationError("create back bad"))
        self.capture(menu._create_room)
        self.context.admin_controller.create_room = original_create
        self.assertIn("create back bad", menu.renderer.errors)

        menu = AdminMenu(self.context, ScriptedRenderer(choices=[None]))
        self.assertIsNone(menu._collect_room_details())
        menu = AdminMenu(self.context, ScriptedRenderer(choices=["N", None]))
        self.assertIsNone(menu._collect_room_details())
        menu = AdminMenu(self.context, ScriptedRenderer(choices=["N", "B", None]))
        self.assertIsNone(menu._collect_room_details())
        menu = AdminMenu(self.context, ScriptedRenderer(choices=["N", "B", "L", ""], prompt_values=[None]))
        self.assertIsNone(menu._collect_room_details())
        menu = AdminMenu(self.context, ScriptedRenderer(choices=["N", "B", "L"], prompt_values=[RoomType.SMALL, None]))
        self.assertIsNone(menu._collect_room_details())
        menu = AdminMenu(
            self.context,
            ScriptedRenderer(choices=["N", "B", "L", None], prompt_values=[RoomType.SMALL, 1]),
        )
        self.assertIsNone(menu._collect_room_details())
        menu = AdminMenu(
            self.context,
            ScriptedRenderer(choices=["N", "B", "L", "Notes"], prompt_values=[RoomType.SMALL, 1, None]),
        )
        self.assertIsNone(menu._collect_room_details())
        menu = AdminMenu(
            self.context,
            ScriptedRenderer(
                choices=["N", "B", "L", "Notes"],
                prompt_values=[RoomType.SMALL, 1, time(8, 0), time(18, 0)],
            ),
        )
        self.assertEqual(menu._collect_room_details()["room_name"], "N")

        menu = AdminMenu(self.context, ScriptedRenderer(prompt_values=[time(9, 0), time(8, 0)], options=[2]))
        self.assertIsNone(menu._collect_opening_times())
        menu = AdminMenu(
            self.context,
            ScriptedRenderer(prompt_values=[time(9, 0), time(8, 0), time(8, 0), time(18, 0)], options=[1]),
        )
        self.assertEqual(menu._collect_opening_times(), (time(8, 0), time(18, 0)))
        menu = AdminMenu(self.context, ScriptedRenderer(prompt_values=[None]))
        self.assertIsNone(menu._collect_opening_times())
        menu = AdminMenu(self.context, ScriptedRenderer(prompt_values=[time(8, 0), None]))
        self.assertIsNone(menu._collect_opening_times())

        menu = AdminMenu(self.context, ScriptedRenderer())
        menu._select_room = lambda _title: None
        self.capture(menu._update_equipment)
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], choices=[None]))
        self.capture(menu._update_equipment)
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], choices=["New equipment"], yes_no=[False]))
        _, output = self.capture(menu._update_equipment)
        self.assertIn("cancelled", output)
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], choices=["New equipment"], yes_no=[True]))
        self.capture(menu._update_equipment)
        self.assertTrue(menu.renderer.successes)
        menu = AdminMenu(self.context, ScriptedRenderer(choices=["Bad"], yes_no=[True], options=[1]))
        select_calls = {"count": 0}

        def select_for_equipment(_title):
            """
            Return one room selection before backing out of equipment retry.
            """
            select_calls["count"] += 1
            return room if select_calls["count"] == 1 else None

        menu._select_room = select_for_equipment
        original_update_equipment = self.context.admin_controller.update_standard_equipment
        self.context.admin_controller.update_standard_equipment = lambda *_args: (
            _ for _ in ()
        ).throw(ValidationError("equipment bad"))
        self.capture(menu._update_equipment)
        self.context.admin_controller.update_standard_equipment = original_update_equipment
        self.assertIn("equipment bad", menu.renderer.errors)

        menu = AdminMenu(self.context, ScriptedRenderer(choices=["Bad"], yes_no=[True], options=[2]))
        menu._select_room = lambda _title: room
        self.context.admin_controller.update_standard_equipment = lambda *_args: (
            _ for _ in ()
        ).throw(ValidationError("equipment back bad"))
        self.capture(menu._update_equipment)
        self.context.admin_controller.update_standard_equipment = original_update_equipment
        self.assertIn("equipment back bad", menu.renderer.errors)

        menu = AdminMenu(self.context, ScriptedRenderer())
        menu._select_room = lambda _title: None
        self.capture(menu._update_opening_hours)
        menu = AdminMenu(self.context, ScriptedRenderer())
        menu._select_room = lambda _title: room
        menu._collect_opening_times = lambda: None
        self.capture(menu._update_opening_hours)
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], yes_no=[False]))
        menu._collect_opening_times = lambda: (time(8, 0), time(20, 0))
        _, output = self.capture(menu._update_opening_hours)
        self.assertIn("cancelled", output)
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], yes_no=[True]))
        menu._select_room = lambda _title: room
        menu._collect_opening_times = lambda: (time(8, 0), time(20, 0))
        self.capture(menu._update_opening_hours)
        self.assertTrue(menu.renderer.successes)

        original_update_hours = self.context.admin_controller.update_opening_hours
        self.context.admin_controller.update_opening_hours = lambda *_args: (
            _ for _ in ()
        ).throw(ValidationError("hours bad"))
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], yes_no=[True]))
        menu._select_room = lambda _title: room
        hours_calls = {"count": 0}

        def collect_hours_retry():
            """
            Return one opening-hours interval before stopping the retry.
            """
            hours_calls["count"] += 1
            return (time(8, 0), time(18, 0)) if hours_calls["count"] == 1 else None

        menu._collect_opening_times = collect_hours_retry
        self.capture(menu._update_opening_hours)
        self.assertIn("hours bad", menu.renderer.errors)

        menu = AdminMenu(self.context, ScriptedRenderer(options=[2], yes_no=[True]))
        select_other_calls = {"count": 0}

        def select_room_then_back(_title):
            """
            Return one room, then back out when another room is requested.
            """
            select_other_calls["count"] += 1
            return room if select_other_calls["count"] == 1 else None

        menu._select_room = select_room_then_back
        menu._collect_opening_times = lambda: (time(8, 0), time(18, 0))
        self.capture(menu._update_opening_hours)
        self.assertIn("hours bad", menu.renderer.errors)

        menu = AdminMenu(self.context, ScriptedRenderer(options=[3], yes_no=[True]))
        menu._select_room = lambda _title: room
        menu._collect_opening_times = lambda: (time(8, 0), time(18, 0))
        self.capture(menu._update_opening_hours)
        self.context.admin_controller.update_opening_hours = original_update_hours
        self.assertIn("hours bad", menu.renderer.errors)

        menu = AdminMenu(self.context, ScriptedRenderer())
        menu._select_room = lambda _title: None
        self.capture(menu._delete_room)
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], yes_no=[False]))
        _, output = self.capture(menu._delete_room)
        self.assertIn("Room deletion cancelled", output)
        menu = AdminMenu(self.context, ScriptedRenderer(yes_no=[True]))
        menu._select_room = lambda _title: room
        self.capture(menu._delete_room)
        self.assertTrue(menu.renderer.successes)
        menu = AdminMenu(self.context, ScriptedRenderer(yes_no=[True], options=[1]))
        delete_calls = {"count": 0}

        def select_for_delete(_title):
            """
            Return one room selection before backing out of delete retry.
            """
            delete_calls["count"] += 1
            return room if delete_calls["count"] == 1 else None

        menu._select_room = select_for_delete
        original_delete = self.context.admin_controller.delete_room
        self.context.admin_controller.delete_room = lambda *_args: (_ for _ in ()).throw(ValidationError("delete bad"))
        self.capture(menu._delete_room)
        self.context.admin_controller.delete_room = original_delete
        self.assertIn("delete bad", menu.renderer.errors)

        menu = AdminMenu(self.context, ScriptedRenderer(yes_no=[True], options=[2]))
        menu._select_room = lambda _title: room
        self.context.admin_controller.delete_room = lambda *_args: (
            _ for _ in ()
        ).throw(ValidationError("delete back bad"))
        self.capture(menu._delete_room)
        self.context.admin_controller.delete_room = original_delete
        self.assertIn("delete back bad", menu.renderer.errors)

        menu = AdminMenu(self.context, ScriptedRenderer(options=[1]))
        self.assertIsNotNone(menu._select_room("Pick"))
        menu = AdminMenu(self.context, ScriptedRenderer(options=[None]))
        self.assertIsNone(menu._select_room("Pick"))
        menu.context.admin_controller.list_rooms = lambda: []
        self.assertIsNone(menu._select_room("Pick"))

        with self.assertRaisesRegex(ValidationError, "Capacity"):
            AdminMenu._parse_capacity_for_type("x", RoomType.SMALL)
        with self.assertRaisesRegex(ValidationError, "capacity"):
            AdminMenu._parse_capacity_for_type("3", RoomType.SMALL)
        with self.assertRaisesRegex(ValidationError, "Room type"):
            AdminMenu._parse_room_type("tiny")
        with self.assertRaisesRegex(ValidationError, "HH:MM"):
            AdminMenu._parse_time("25:99")
        self.assertEqual(AdminMenu._parse_capacity_for_type("1", RoomType.SMALL), 1)
        self.assertEqual(AdminMenu._parse_non_negative_money("1.25"), Decimal("1.25"))

    def test_admin_booking_status_flow_paths(self):
        """Cover admin booking selection, check-in, check-out, and no-show branches."""
        student = self.login_student1()
        booking = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            True,
        )
        menu = AdminMenu(self.context, ScriptedRenderer(options=[None]))
        self.assertIsNone(menu._select_booking("Pick", {BookingStatus.CHECKED_OUT}, "empty"))
        menu = AdminMenu(self.context, ScriptedRenderer())
        menu._select_booking = lambda *_args: None
        self.capture(menu._check_in)

        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], yes_no=[False]))
        _, output = self.capture(menu._check_in)
        self.assertIn("Check-in cancelled", output)

        menu = AdminMenu(self.context, ScriptedRenderer(options=[1, 2], yes_no=[True]))
        self.capture(menu._check_in)
        self.assertTrue(menu.renderer.errors)
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], yes_no=[True]))
        menu._select_booking = lambda *_args: booking
        original_check_in = self.context.admin_controller.check_in
        self.context.admin_controller.check_in = lambda *_args: (_ for _ in ()).throw(ValidationError("checkin bad"))
        self.capture(menu._check_in)
        self.context.admin_controller.check_in = original_check_in
        self.assertIn("checkin bad", menu.renderer.errors)

        self.clock.set_now(booking.time_slot.start_datetime)
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], yes_no=[True]))
        self.capture(menu._check_in)
        self.assertIn("Booking checked in.", menu.renderer.successes)

        menu = AdminMenu(self.context, ScriptedRenderer())
        menu._select_booking = lambda *_args: None
        self.capture(menu._check_out)
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], yes_no=[None]))
        self.capture(menu._check_out)
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], yes_no=[False], prompt_values=[Decimal("10.00")]))
        self.capture(menu._check_out)
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], yes_no=[False], prompt_values=[None]))
        self.capture(menu._check_out)
        menu = AdminMenu(
            self.context,
            ScriptedRenderer(options=[1], yes_no=[False, True], prompt_values=[Decimal("10.00")], choices=[None]),
        )
        self.capture(menu._check_out)

        menu = AdminMenu(
            self.context,
            ScriptedRenderer(options=[1], yes_no=[False, True], prompt_values=[Decimal("10.00")], choices=["Scratch"]),
        )
        self.capture(menu._check_out)
        self.assertTrue(menu.renderer.successes)
        menu = AdminMenu(self.context, ScriptedRenderer(yes_no=[True, True], options=[1]))
        menu._select_booking = lambda *_args: booking
        original_check_out = self.context.admin_controller.check_out
        self.context.admin_controller.check_out = lambda *_args: (_ for _ in ()).throw(ValidationError("checkout bad"))
        self.capture(menu._check_out)
        self.context.admin_controller.check_out = original_check_out
        self.assertIn("checkout bad", menu.renderer.errors)
        menu = AdminMenu(self.context, ScriptedRenderer(yes_no=[True, True], options=[2]))
        menu._select_booking = lambda *_args: booking
        self.context.admin_controller.check_out = lambda *_args: (
            _ for _ in ()
        ).throw(ValidationError("checkout back bad"))
        self.capture(menu._check_out)
        self.context.admin_controller.check_out = original_check_out
        self.assertIn("checkout back bad", menu.renderer.errors)

        no_equipment = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(12, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        self.clock.set_now(no_equipment.time_slot.start_datetime)
        self.context.admin_controller.check_in(no_equipment.booking_id)
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], yes_no=[True]))
        _, output = self.capture(menu._check_out)
        self.assertIn("No additional equipment", output)

        future = self.context.booking_controller.confirm_booking(
            student.account_id,
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 3), time(10, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        self.clock.set_now(future.time_slot.end_datetime)
        menu = AdminMenu(self.context, ScriptedRenderer())
        menu._select_booking = lambda *_args: None
        self.capture(menu._mark_no_show)
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], yes_no=[False]))
        _, output = self.capture(menu._mark_no_show)
        self.assertIn("No-show marking cancelled", output)
        menu = AdminMenu(self.context, ScriptedRenderer(options=[1], yes_no=[True]))
        self.capture(menu._mark_no_show)
        self.assertIn("Booking marked as no-show.", menu.renderer.successes)
        no_show_booking = BookingRepository(self.data_dir).find_by_id(future.booking_id)
        menu = AdminMenu(self.context, ScriptedRenderer())
        menu._select_booking = lambda *_args: None
        self.capture(menu._confirm_show)
        menu = AdminMenu(self.context, ScriptedRenderer(yes_no=[False]))
        menu._select_booking = lambda *_args: no_show_booking
        _, output = self.capture(menu._confirm_show)
        self.assertIn("Show confirmation cancelled", output)
        menu = AdminMenu(self.context, ScriptedRenderer(yes_no=[True]))
        menu._select_booking = lambda *_args: no_show_booking
        self.capture(menu._confirm_show)
        self.assertIn("Booking confirmed as show.", menu.renderer.successes)
        menu = AdminMenu(self.context, ScriptedRenderer(yes_no=[True], options=[1]))
        menu._select_booking = lambda *_args: future
        original_mark_no_show = self.context.admin_controller.mark_no_show
        self.context.admin_controller.mark_no_show = lambda *_args: (
            _ for _ in ()
        ).throw(ValidationError("noshow bad"))
        self.capture(menu._mark_no_show)
        self.context.admin_controller.mark_no_show = original_mark_no_show
        self.assertIn("noshow bad", menu.renderer.errors)
        menu = AdminMenu(self.context, ScriptedRenderer(yes_no=[True], options=[2]))
        menu._select_booking = lambda *_args: future
        self.context.admin_controller.mark_no_show = lambda *_args: (
            _ for _ in ()
        ).throw(ValidationError("noshow back bad"))
        self.capture(menu._mark_no_show)
        self.context.admin_controller.mark_no_show = original_mark_no_show
        self.assertIn("noshow back bad", menu.renderer.errors)

        menu = AdminMenu(self.context, ScriptedRenderer(options=[None]))
        self.assertIsNone(menu._select_booking("Pick", {BookingStatus.CONFIRMED}, "empty"))
        menu = AdminMenu(self.context, ScriptedRenderer(options=[None]))
        self.context.admin_controller.list_bookings = lambda: [future]
        self.assertIsNone(menu._select_booking("Pick", None, "empty"))
        menu = AdminMenu(self.context, ScriptedRenderer())
        menu.context.admin_controller.list_bookings = lambda: [future]
        _, output = self.capture(menu._bookings)
        self.assertIn(future.booking_id, output)

    def test_admin_archived_room_labels_and_opening_hour_fallbacks(self):
        """Cover admin summary fallback labels for archived room references."""
        menu = AdminMenu(self.context, ScriptedRenderer())
        booking = Booking(
            booking_id="B-ARCHIVE",
            student_account_id="student-001",
            room_id="missing-room",
            time_slot=TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            status=BookingStatus.CONFIRMED,
            room_charge=Decimal("10.00"),
            room_payment_amount=Decimal("10.00"),
            package_hours_applied=Decimal("0.0"),
            promo_code="",
            promo_discount=Decimal("0.00"),
            equipment_requested=False,
            deposit_id="",
            created_at=self.clock.now(),
        )
        BookingRepository(self.data_dir).save_booking(booking)

        self.assertEqual(menu._room_label_by_id("missing-room"), "missing-room")
        self.assertIn("missing-room", menu._booking_summary(booking))
        room_controller = menu.context.room_controller
        menu.context.room_controller = SimpleNamespace(room_details=lambda _room_id: (_ for _ in ()).throw(NotFoundError()))
        self.assertEqual(menu._opening_hours_label("missing-room"), "No opening hours recorded")
        menu.context.room_controller = room_controller

    def test_student_archived_room_label_fallbacks_and_cancellation_review_warnings(self):
        """Cover student fallback labels and cancellation warning output."""
        menu = StudentMenu(self.context, ScriptedRenderer())
        self.assertEqual(menu._room_label("missing-room"), "missing-room")
        room_controller = menu.context.room_controller
        menu.context.room_controller = SimpleNamespace(room_details=lambda _room_id: (_ for _ in ()).throw(NotFoundError()))
        self.assertEqual(menu._opening_hours_label("missing-room"), "No opening hours recorded")
        menu.context.room_controller = room_controller

        booking = self.context.booking_controller.confirm_booking(
            "student-001",
            "ROOM-SMALL-1",
            TimeSlot(date(2026, 5, 2), time(10, 0), Decimal("1.0")),
            False,
            "",
            False,
        )
        preview = {
            "booking": booking,
            "is_late": True,
            "cash_refund": Decimal("5.00"),
            "deposit_refund": Decimal("0.00"),
            "package_hours_restored": Decimal("0.0"),
            "will_create_strike": True,
            "will_create_ban": True,
        }
        _, output = self.capture(lambda: menu._print_cancellation_review(preview))
        self.assertIn("will record one late-cancellation strike", output)
        self.assertIn("expected to trigger a booking ban", output)

        strike = Strike("S", "student-001", StrikeType.LATE_CANCELLATION, self.clock.now(), "late")
        ban = BookingBan("B", "student-001", date(2026, 5, 1), date(2026, 8, 1), BanStatus.ACTIVE, "ban")
        fake_result = {
            "is_late": True,
            "cash_refund": Decimal("5.00"),
            "deposit_refund": Decimal("0.00"),
            "package_hours_restored": Decimal("0.0"),
            "strike": strike,
            "ban": ban,
        }
        menu.context.booking_controller.preview_cancellation = lambda *_args: preview
        menu.context.booking_controller.cancel_booking = lambda *_args: fake_result
        menu.context.booking_controller.list_cancellable_bookings = lambda *_args: [booking]
        menu.renderer = ScriptedRenderer(options=[1], yes_no=[True])
        _, output = self.capture(lambda: menu._cancel_booking(self.login_student1()))
        self.assertIn("One late-cancellation strike", output)
        self.assertIn("Booking ban started", output)
