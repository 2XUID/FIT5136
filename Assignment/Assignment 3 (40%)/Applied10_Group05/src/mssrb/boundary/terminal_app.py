"""
Provide the top-level terminal boundary for MSSRB.

Boundary classes collect input, print output, and delegate use cases to
controllers. They do not enforce business rules directly.
"""

from datetime import date, time
from decimal import Decimal
from pathlib import Path
from typing import cast

from mssrb.app import build_app_context
from mssrb.boundary.admin_menu import AdminMenu
from mssrb.boundary.menu_renderer import (
    MenuRenderer,
    format_opening_hours,
    parse_decimal,
    parse_optional_date,
    parse_optional_positive_int,
    parse_optional_room_type,
    parse_required_time,
)
from mssrb.boundary.student_menu import StudentMenu
from mssrb.entity.admin import Admin
from mssrb.entity.enums import RoomType
from mssrb.entity.student import Student
from mssrb.util.constants import APP_NAME, ROOM_TYPE_CAPACITY
from mssrb.util.exceptions import MSSRBError, ValidationError
from mssrb.util.money import format_money
from mssrb.validator.account_validator import AccountValidator

FILTER_CLEAR_OPTION = 2
FILTER_BACK_OPTION = 3


class TerminalApp:
    """
    Run the public terminal menu and route users into role-specific menus.

    The app builds an AppContext once at startup and after demo-data reset so all
    controllers use the same CSV-backed repositories.
    """

    def __init__(self, data_dir: Path) -> None:
        """
        Initialize the terminal app with its data directory and controllers.

        The data_dir parameter points to the CSV data folder. A shared renderer
        and AppContext are created for the public, student, and admin menus.
        """
        self.data_dir = data_dir
        self.renderer = MenuRenderer()
        self.context = build_app_context(data_dir, include_demo_activity=True)

    def run(self) -> None:
        """
        Display the public menu until the user chooses to exit.

        This method routes menu choices to login, registration, room browsing,
        demo reset, or exit. It does not return a value.
        """
        while True:
            self.renderer.title(APP_NAME)
            self.renderer.options(["Log in", "Register student", "Browse rooms", "Reset demo data", "Exit"])
            choice = self.renderer.choice()
            try:
                if choice == "1":
                    self._login()
                elif choice == "2":
                    self._register()
                elif choice == "3":
                    self._browse_rooms()
                elif choice == "4":
                    self._reset_demo_data()
                elif choice == "5":
                    print("Goodbye.")
                    return
                else:
                    self.renderer.error("Invalid menu option.")
                    self.renderer.pause()
            except (MSSRBError, ValueError) as error:
                self.renderer.error(str(error))
                self.renderer.pause()

    def _login(self) -> None:
        """
        Authenticate a user and open the menu matching the account role.

        Email and password are collected from the terminal, then the resulting
        Student or Admin account is routed to its boundary menu.
        """
        while True:
            email = self.renderer.choice_or_back("Email")
            if email is None:
                return
            password = self.renderer.secret_or_back("Password")
            if password is None:
                return
            try:
                account = self.context.auth_controller.login(email, password)
            except MSSRBError as error:
                self.renderer.error(str(error))
                self.renderer.options(["Retry login", "Back to main menu"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return
            if isinstance(account, Student):
                StudentMenu(self.context, self.renderer).run(account)
            elif isinstance(account, Admin):
                AdminMenu(self.context, self.renderer).run(account)
            return

    def _register(self) -> None:
        """
        Collect student registration fields for AuthController.

        The method validates terminal input through helper parsers before
        asking the auth controller to create a student account.
        """
        while True:
            first_name = self.renderer.prompt_value(
                "First name",
                lambda value: self._parse_required_text(value, "First name"),
            )
            if first_name is None:
                return
            last_name = self.renderer.prompt_value(
                "Last name",
                lambda value: self._parse_required_text(value, "Last name"),
            )
            if last_name is None:
                return
            student_id = self.renderer.prompt_value("Student ID (8 digits)", self._parse_new_student_id)
            if student_id is None:
                return
            email = self.renderer.prompt_value("Monash student email", self._parse_new_student_email)
            if email is None:
                return
            password = self.renderer.prompt_secret("Password", self._parse_registration_password)
            if password is None:
                return
            phone = self.renderer.prompt_value("Australian phone number", AccountValidator.normalize_phone)
            if phone is None:
                return
            try:
                student = self.context.auth_controller.register_student(
                    first_name,
                    last_name,
                    student_id,
                    email,
                    password,
                    phone,
                )
            except MSSRBError as error:
                self.renderer.error(str(error))
                self.renderer.options(["Retry registration", "Back to main menu"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return
            self.renderer.success(f"Student registered: {student.email}")
            self.renderer.pause()
            return

    @staticmethod
    def _parse_required_text(value: str, label: str) -> str:
        """
        Validate and trim required registration text.

        The label parameter is used in validation messages. The stripped value
        is returned when it is not blank.
        """
        AccountValidator.validate_required(value, label)
        return value.strip()

    def _parse_new_student_id(self, value: str) -> str:
        """
        Validate student ID format and uniqueness during registration input.

        Returns the normalized student ID, or raises ValidationError if it
        already exists.
        """
        student_id = AccountValidator.normalize_student_id(value)
        if self.context.auth_controller.auth_service.account_repository.find_student_by_student_id(student_id):
            raise ValidationError("Student ID already exists.")
        return student_id

    def _parse_new_student_email(self, value: str) -> str:
        """
        Validate student email domain and uniqueness during registration input.

        Returns the normalized email, or raises ValidationError if it already
        exists.
        """
        email = value.strip().lower()
        AccountValidator.validate_student_email(email)
        if self.context.auth_controller.auth_service.account_repository.find_by_email(email):
            raise ValidationError("Student email already exists.")
        return email

    @staticmethod
    def _parse_registration_password(value: str) -> str:
        """
        Validate password policy during registration input.

        The original value is returned after it passes AccountValidator rules.
        """
        AccountValidator.validate_password(value)
        return value

    def _reset_demo_data(self) -> None:
        """
        Reset demo CSV data only after admin credentials are supplied.

        Confirming this flow rewrites the CSV demo data and rebuilds the app
        context so repositories point at the fresh files.
        """
        if not self._confirm_admin_credentials("Reset demo data"):
            self.renderer.pause()
            return
        confirmed = self.renderer.yes_no_or_back("Reset all demo CSV data?")
        if not confirmed:
            print("Demo reset cancelled. No CSV data was changed.")
            self.renderer.pause()
            return
        # Reset is a demonstration convenience; normal startup preserves CSV
        # data through build_app_context.
        self.context.seed_service.reset_data(include_demo_activity=True)
        self.context = build_app_context(self.data_dir, include_demo_activity=True)
        self.renderer.success("Demo CSV data reset.")
        self.renderer.pause()

    def _confirm_admin_credentials(self, action_label: str) -> bool:
        """
        Return True when the user supplies valid admin credentials.

        The action_label parameter is displayed in the confirmation title.
        False is returned for back, failed login, or non-admin accounts.
        """
        self.renderer.title(f"Admin Confirmation - {action_label}")
        email = self.renderer.choice_or_back("Admin email")
        if email is None:
            return False
        password = self.renderer.secret_or_back("Admin password")
        if password is None:
            return False
        try:
            account = self.context.auth_controller.login(email, password)
        except MSSRBError:
            self.renderer.error("Admin authentication failed.")
            return False
        if not isinstance(account, Admin):
            self.renderer.error("Admin account required.")
            return False
        return True

    def _browse_rooms(self) -> None:
        """
        Collect optional public room-search filters.

        Availability filtering is optional because unauthenticated users can
        inspect the catalogue before logging in or registering.
        Returns to the public menu when the user backs out.
        """
        filters: dict[str, object] = {}
        while True:
            rooms = self.context.room_controller.search_rooms(
                building=str(filters.get("building", "")),
                location=str(filters.get("location", "")),
                room_type=cast(RoomType | None, filters.get("room_type")),
                capacity=cast(int | None, filters.get("capacity")),
                booking_date=cast(date | None, filters.get("booking_date")),
                start_time=cast(time | None, filters.get("start_time")),
                duration_hours=cast(Decimal | None, filters.get("duration_hours")),
            )
            self.renderer.title("Browse rooms")
            if rooms:
                self._print_room_results(rooms, filters)
            else:
                print("No suitable rooms found. Change filters or return to the menu.")
            filter_option = len(rooms) + 1
            clear_option = len(rooms) + 2
            back_option = len(rooms) + 3
            print(f"{filter_option}. Filter / change filters")
            print(f"{clear_option}. Clear all filters")
            print(f"{back_option}. Back to main menu")
            choice = self.renderer.option(back_option, "Enter a room number to view details")
            if choice is None or choice == back_option:
                return
            if choice == filter_option:
                new_filters = self._collect_room_filters()
                if new_filters is not None:
                    filters = new_filters
                continue
            if choice == clear_option:
                filters = {}
                continue
            room = rooms[choice - 1]
            room, opening_hours = self.context.room_controller.room_details(room.room_id)
            self.renderer.title("Room Details")
            print(f"Room: {room.room_id} - {room.room_name}")
            print(f"Building: {room.building}")
            print(f"Location: {room.location}")
            print(f"Type: {room.room_type.value.title()}")
            print(f"Capacity: {room.capacity}")
            print(f"Price: {format_money(room.hourly_rate)}/hr")
            print(f"Opening hours: {format_opening_hours(opening_hours)}")
            print(f"Standard equipment: {room.standard_equipment}")
            print(f"Characteristics: {room.characteristics}")
            self.renderer.options(["Back to room results"])
            self.renderer.option(1)

    def _print_room_results(self, rooms: list, filters: dict[str, object]) -> None:
        """Print public room results in a readable multi-line card format."""
        status_label = (
            "AVAILABLE"
            if filters.get("booking_date")
            and filters.get("start_time")
            and filters.get("duration_hours")
            else "-"
        )
        separator = "-" * 120

        for index, room in enumerate(rooms, start=1):
            print(separator)
            print(f"[{index}] {room.room_id} - {room.room_name}")
            print(
                f"    Type     : {room.room_type.value.title():<10} "
                f"Capacity: {room.capacity:<4} "
                f"Price: {format_money(room.hourly_rate)}/hr"
            )
            print(f"    Building : {room.building}")
            print(f"    Location : {room.location}")
            print(f"    Hours    : {self._opening_hours_label(room.room_id)}")
            print(f"    Equipment: {room.standard_equipment}")
            print(f"    Notes    : {room.characteristics or 'No extra characteristics recorded'}")
            print(f"    Status   : {status_label}")

        print(separator)
    def _collect_room_filters(self) -> dict[str, object] | None:
        """
        Collect public room filters with local retry/back handling.

        Returns a filter dictionary, an empty dictionary when filters are
        cleared, or None when the visitor backs out.
        """
        while True:
            self.renderer.title("Filter rooms")
            keep_going, room_type = self._prompt_filter_value(
                "Room type SMALL/MEDIUM/LARGE (blank for any)",
                parse_optional_room_type,
            )
            if not keep_going:
                return None
            capacity_prompt = self._capacity_filter_prompt(room_type)
            keep_going, capacity = self._prompt_filter_value(
                capacity_prompt,
                lambda value: self._parse_capacity_filter_for_type(value, room_type),
            )
            if not keep_going:
                return None
            building = self.renderer.choice_or_back("Building keyword (blank for any)")
            if building is None:
                return None
            location = self.renderer.choice_or_back("Location keyword (blank for any)")
            if location is None:
                return None
            keep_going, booking_date = self._prompt_filter_value(
                "Date YYYY-MM-DD or DD/MM/YYYY (blank to skip availability filter)",
                parse_optional_date,
            )
            if not keep_going:
                return None
            start_time: time | None = None
            duration: Decimal | None = None
            # Public browsing can skip availability, but a date requires the
            # matching time and duration to form a complete slot.
            if booking_date:
                start_time = self.renderer.prompt_value("Start time HH:MM", parse_required_time)
                if start_time is None:
                    return None
                duration = self.renderer.prompt_value("Duration hours (0.5 increments)", parse_decimal)
                if duration is None:
                    return None
            self.renderer.options(["Apply filters", "Clear all filters", "Back to room list"])
            choice = self.renderer.option(3)
            if choice is None or choice == FILTER_BACK_OPTION:
                return None
            if choice == FILTER_CLEAR_OPTION:
                return {}
            return {
                "room_type": room_type,
                "capacity": capacity,
                "building": building,
                "location": location,
                "booking_date": booking_date,
                "start_time": start_time,
                "duration_hours": duration,
            }
    @staticmethod
    def _capacity_filter_prompt(room_type: RoomType | None) -> str:
        """Return a capacity filter prompt that reflects the selected room type."""
        if room_type is None:
            return "Minimum capacity (blank for any)"

        _, high = ROOM_TYPE_CAPACITY[room_type]
        return (
            f"Minimum capacity for {room_type.value} rooms "
            f"(blank for any, max {high})"
        )

    @staticmethod
    def _parse_capacity_filter_for_type(value: str, room_type: RoomType | None) -> int | None:
        """
        Parse a minimum-capacity filter and reject impossible room-type combinations.

        The field is a minimum capacity, so values below a type's lower bound are still
        harmless, but values above the selected type's maximum capacity can never match.
        """
        capacity = parse_optional_positive_int(value, "Minimum capacity")
        if capacity is None or room_type is None:
            return capacity

        low, high = ROOM_TYPE_CAPACITY[room_type]
        if capacity > high:
            raise ValidationError(
                f"Minimum capacity {capacity} cannot match {room_type.value} rooms. "
                f"{room_type.value} room capacity range is {low}-{high}. "
                "Choose another room type or lower the minimum capacity."
            )

        return capacity
    def _prompt_filter_value(self, prompt: str, parser):
        """
        Prompt for an optional filter while distinguishing blank from back.

        The parser receives terminal text and may raise validation errors.
        Returns a keep-going flag and the parsed value.
        """
        while True:
            value = self.renderer.choice_or_back(prompt)
            if value is None:
                return False, None
            try:
                return True, parser(value)
            except (MSSRBError, ValueError) as error:
                self.renderer.error(str(error))

    def _opening_hours_label(self, room_id: str) -> str:
        """
        Return a terminal-friendly opening-hours label for a public room list.

        The room_id is resolved through the room controller, with a readable
        fallback when opening hours cannot be loaded.
        """
        try:
            _, opening_hours = self.context.room_controller.room_details(room_id)
        except MSSRBError:
            return "No opening hours recorded"
        return format_opening_hours(opening_hours)
