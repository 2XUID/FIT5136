"""
Provide the student terminal boundary for MSSRB.

The menu handles prompts and output for profile, room search, booking checkout,
cancellation, funds, package purchase, and history workflows.
"""

from decimal import Decimal
from typing import cast

from mssrb.boundary.menu_renderer import (
    MenuRenderer,
    format_opening_hours,
    parse_decimal,
    parse_optional_date,
    parse_optional_positive_int,
    parse_optional_room_type,
    parse_required_date,
    parse_required_time,
)
from mssrb.entity.ban import BookingBan
from mssrb.entity.booking import Booking
from mssrb.entity.enums import BanStatus, RoomType
from mssrb.entity.room import Room
from mssrb.entity.student import Student
from mssrb.entity.time_slot import TimeSlot
from mssrb.util.constants import (
    PACKAGE_HOURS,
    PACKAGE_PRICE,
    ROOM_TYPE_CAPACITY,
)
from mssrb.util.exceptions import MSSRBError, ValidationError
from mssrb.util.money import format_money
from mssrb.validator.account_validator import AccountValidator

WALLET_ADD_FUNDS_OPTION = 1
WALLET_PURCHASE_PACKAGE_OPTION = 2
WALLET_MONEY_HISTORY_OPTION = 3
WALLET_PACKAGE_USAGE_OPTION = 4
WALLET_CONDUCT_HISTORY_OPTION = 5
WALLET_FULL_HISTORY_OPTION = 6
WALLET_BACK_OPTION = 7
FILTER_CLEAR_OPTION = 2
FILTER_BACK_OPTION = 3
CHECKOUT_MODIFY_OPTION = 1
CHECKOUT_CANCEL_OPTION = 2
ROOM_ID_LABEL_MAX_LENGTH = 16
ROOM_ID_LABEL_PREFIX_LENGTH = 13


class StudentMenu:
    """
    Run student-facing terminal workflows.

    Business validation stays in controllers and services so the boundary can
    remain a thin input/output layer.
    """

    def __init__(self, context, renderer: MenuRenderer) -> None:
        """
        Initialize the student boundary with shared app context and renderer.

        The context provides controllers for student use cases, and renderer
        handles all terminal prompts and feedback.
        """
        self.context = context
        self.renderer = renderer

    def run(self, student: Student) -> None:
        """
        Display the student menu until the student logs out.

        The student parameter supplies the signed-in account for each workflow.
        This method prints menu screens and does not return a value.
        """
        while True:
            self.renderer.title(f"Student Menu - {student.email}")
            active_ban = self._current_active_ban(
                self.context.student_controller.bans(student.account_id)
            )
            if active_ban is not None:
                print(f"Booking access: BANNED until {active_ban.end_date.isoformat()}.")
            self.renderer.options(
                [
                    "View profile",
                    "Browse rooms",
                    "Make booking",
                    "View bookings",
                    "Cancel booking",
                    "Wallet & History",
                    "Log out",
                ]
            )
            choice = self.renderer.choice()
            try:
                if choice == "1":
                    student = self._profile(student)
                elif choice == "2":
                    self._browse_rooms(student)
                elif choice == "3":
                    self._make_booking(student)
                elif choice == "4":
                    self._print_bookings(student)
                elif choice == "5":
                    self._cancel_booking(student)
                elif choice == "6":
                    self._wallet(student)
                elif choice == "7":
                    return
                else:
                    self.renderer.error("Invalid menu option.")
            except (MSSRBError, ValueError) as error:
                self.renderer.error(str(error))
            self.renderer.pause()

    def _profile(self, student: Student) -> Student:
        """
        Print current profile details and offer phone editing from the profile screen.

        The latest profile is read through the student controller. The returned
        Student object reflects any phone update made in this screen.
        """
        while True:
            profile = self.context.student_controller.profile(student.account_id)
            self.renderer.title("Account Profile")
            bans = self.context.student_controller.bans(profile.account_id)
            profile_rows = [
                ["Name", profile.full_name()],
                ["Student ID", profile.student_id],
                ["Email", profile.email],
                ["Phone", profile.phone],
                ["Balance", format_money(profile.balance)],
            ]
            profile_rows.extend(self._booking_access_rows(bans))
            self._print_table(["Field", "Value"], profile_rows)
            self.renderer.options(["Edit phone number", "Back to Student Menu"])
            choice = self.renderer.option(2)
            if choice in {None, 2}:
                return profile
            student = self._edit_phone(profile)

    def _wallet(self, student: Student) -> None:
        """
        Show student balance, package entitlement, and account activity options.

        The student parameter supplies the account ID for wallet actions and
        history views.
        """
        while True:
            profile = self.context.student_controller.profile(student.account_id)
            packages = self.context.student_controller.packages(student.account_id)
            package_hours = sum(
                (package.hours_remaining for package in packages),
                Decimal("0.0"),
            )
            active_bans = [
                ban
                for ban in self.context.student_controller.bans(student.account_id)
                if ban.status == BanStatus.ACTIVE
            ]

            self.renderer.title(f"Wallet & History - {student.email}")
            summary_rows = [
                ["Balance", format_money(profile.balance)],
                ["Small-room package hours", package_hours],
            ]
            summary_rows.extend(self._booking_access_rows(active_bans))
            self._print_table(["Field", "Value"], summary_rows)
            self.renderer.options(
                [
                    "Add funds",
                    "Purchase small-room package",
                    "View money history",
                    "View package usage",
                    "View strikes and bans",
                    "View full activity summary",
                    "Back to Student Menu",
                ]
            )
            choice = self.renderer.option(WALLET_BACK_OPTION)
            try:
                if choice is None or choice == WALLET_BACK_OPTION:
                    return
                actions = {
                    WALLET_ADD_FUNDS_OPTION: lambda: self._add_funds(student),
                    WALLET_PURCHASE_PACKAGE_OPTION: lambda: self._purchase_package(student),
                    WALLET_MONEY_HISTORY_OPTION: lambda: self._print_money_history(student),
                    WALLET_PACKAGE_USAGE_OPTION: lambda: self._print_package_usage(student),
                    WALLET_CONDUCT_HISTORY_OPTION: lambda: self._print_conduct_history(student),
                    WALLET_FULL_HISTORY_OPTION: lambda: self._history(student),
                }
                action = actions.get(choice)
                if action is not None:
                    action()
            except (MSSRBError, ValueError) as error:
                self.renderer.error(str(error))
            self.renderer.pause()

    def _edit_phone(self, student: Student) -> Student:
        """
        Collect, validate, confirm, and save the editable phone field.

        The student parameter is returned unchanged when the user backs out or
        enters the existing phone number.
        """
        new_phone = self.renderer.prompt_value(
            "New Australian phone number",
            AccountValidator.normalize_phone,
        )
        if new_phone is None:
            return student
        if new_phone == student.phone:
            print("Phone number is unchanged.")
            return student
        print(f"Current phone: {student.phone}")
        print(f"New phone: {new_phone}")
        confirmed = self.renderer.yes_no_or_back("Save this phone number?")
        if not confirmed:
            print("Phone update cancelled. No profile changes were saved.")
            return student
        updated = self.context.student_controller.update_phone(student.account_id, new_phone)
        self.renderer.success("Phone number updated. Other profile fields are read-only.")
        return updated

    def _browse_rooms(self, student: Student) -> None:
        """
        Browse rooms with numbered results, details, filters, and optional booking.

        The student parameter is passed through so the shared browser can show
        booking options when needed.
        """
        self._room_browser(student, booking_mode=False)

    def _make_booking(self, student: Student) -> None:
        """
        Start booking from a numbered room list so students do not need to remember IDs.

        The student parameter identifies the account used for checkout.
        """
        self._room_browser(student, booking_mode=True)

    def _room_browser(self, student: Student, booking_mode: bool) -> None:
        """
        Show room results, filter controls, details, and booking entry points.

        booking_mode decides whether selecting a room opens checkout or a detail
        screen. The method keeps filters in memory for the current visit.
        """
        filters: dict[str, object] = {}
        while True:
            rooms = self._search_rooms(student, filters)
            self.renderer.title("Choose a room to book" if booking_mode else "Browse rooms")
            if rooms:
                self._print_room_results(rooms, filters)
            else:
                print("No suitable rooms found. Change filters or return to the menu.")
            filter_option = len(rooms) + 1
            clear_option = len(rooms) + 2
            back_option = len(rooms) + 3
            print(f"{filter_option}. Filter / change filters")
            print(f"{clear_option}. Clear all filters")
            print(f"{back_option}. Back to Student Menu")
            prompt = "Enter a room number to book" if booking_mode else "Enter a room number to view details"
            choice = self.renderer.option(back_option, prompt)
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
            if booking_mode:
                self._booking_request_for_room(student, room)
                return
            self._room_details(student, room)

    def _search_rooms(self, student: Student, filters: dict[str, object]) -> list[Room]:
        """
        Run room search using the current terminal filters.

        The student account ID is passed to the controller so availability rules
        can consider bans or student-specific booking limits.
        """
        return self.context.room_controller.search_rooms(
            building=str(filters.get("building", "")),
            location=str(filters.get("location", "")),
            room_type=filters.get("room_type"),
            capacity=filters.get("capacity"),
            booking_date=filters.get("booking_date"),
            start_time=filters.get("start_time"),
            duration_hours=filters.get("duration_hours"),
            student_account_id=student.account_id,
        )

    def _collect_room_filters(self) -> dict[str, object] | None:
        """
        Collect room filters with local retry/back handling.

        Returns a filter dictionary, an empty dictionary when filters are
        cleared, or None when the student backs out.
        """
        while True:
            self.renderer.title("Filter rooms")
            keep_going, room_type = self._prompt_filter_value(
                "Room type SMALL/MEDIUM/LARGE (blank for any)",
                parse_optional_room_type,
            )
            if not keep_going:
                return None

            keep_going, capacity = self._prompt_filter_value(
                "Minimum capacity (blank for any)",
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
            start_time = None
            duration = None
            # Availability search only makes sense when the user supplies a
            # complete date, start time, and duration.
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
    def _room_type_capacity_rules_text() -> str:
        """
        Return room-type capacity rules for student filter error messages.

        The returned text lists every room type and its allowed capacity range.
        """
        lines = ["Room type rules:"]
        for room_type in (RoomType.SMALL, RoomType.MEDIUM, RoomType.LARGE):
            low, high = ROOM_TYPE_CAPACITY[room_type]
            lines.append(f"  {room_type.value}: capacity {low}-{high}")
        return "\n".join(lines)

    def _parse_capacity_filter_for_type(self, value: str, room_type: RoomType | None) -> int | None:
        """
        Parse the optional capacity filter.

        If no room type is selected, only validate that capacity is a positive integer.
        If a room type is selected, the entered capacity must match that room type's
        confirmed capacity range.
        Returns the parsed capacity, or None for a blank filter.
        """
        capacity = parse_optional_positive_int(value, "Minimum capacity")

        if capacity is None or room_type is None:
            return capacity

        low, high = ROOM_TYPE_CAPACITY[room_type]
        if capacity < low or capacity > high:
            raise ValidationError(
                f"Minimum capacity {capacity} does not match {room_type.value} room capacity range {low}-{high}.\n"
                f"{self._room_type_capacity_rules_text()}"
            )

        return capacity

    def _prompt_filter_value(self, prompt: str, parser):
        """
        Prompt for an optional filter while distinguishing blank from back.

        The parser receives the terminal text. Returns a tuple of keep-going
        flag and parsed value.
        """
        while True:
            value = self.renderer.choice_or_back(prompt)
            if value is None:
                return False, None
            try:
                return True, parser(value)
            except (MSSRBError, ValueError) as error:
                self.renderer.error(str(error))

    def _print_room_results(self, rooms: list[Room], filters: dict[str, object]) -> None:
        """
        Print numbered room results with enough detail to avoid memorising IDs.

        The filters parameter is used only to decide whether an availability
        status should be displayed.
        """
        has_availability_filter = (
            filters.get("booking_date")
            and filters.get("start_time")
            and filters.get("duration_hours")
        )

        separator = "-" * 115

        for index, room in enumerate(rooms, start=1):
            status_label = "AVAILABLE" if has_availability_filter else "-"
            room_id_label = (
                room.room_id
                if len(room.room_id) <= ROOM_ID_LABEL_MAX_LENGTH
                else f"{room.room_id[:ROOM_ID_LABEL_PREFIX_LENGTH]}..."
            )

            print(separator)
            print(f"[{index}] {room_id_label} - {room.room_name}")
            print(
                f"    Type     : {room.room_type.value.title():<10} "
                f"Capacity: {room.capacity:<3} "
                f"Price: {format_money(room.hourly_rate)}/hr"
            )
            print(f"    Building : {room.building}")
            print(f"    Location : {room.location}")
            print(f"    Hours    : {self._opening_hours_label(room.room_id)}")
            print(f"    Equipment: {room.standard_equipment}")
            print(f"    Notes    : {room.characteristics or 'No extra characteristics recorded'}")
            print(f"    Status   : {status_label}")
        print(separator)

    def _room_details(self, student: Student, room: Room) -> None:
        """
        Show room details and allow booking directly from the detail screen.

        The student and room parameters are used if the student chooses to book
        from the detail screen.
        """
        while True:
            _, opening_hours = self.context.room_controller.room_details(room.room_id)
            self.renderer.title("Room Details")
            print(f"Room: {room.room_id} - {room.room_name}")
            print(f"Building: {room.building}")
            print(f"Location: {room.location}")
            print(f"Type: {room.room_type.value.title()}")
            print(f"Capacity: {room.capacity}")
            print(f"Price: {format_money(room.hourly_rate)}/hr")
            print(f"Opening hours: {self._format_opening_hours(opening_hours)}")
            print(f"Standard equipment: {room.standard_equipment}")
            print(f"Characteristics: {room.characteristics}")
            self.renderer.options(["Book this room", "Back to room results"])
            choice = self.renderer.option(2)
            if choice in {None, 2}:
                return
            self._booking_request_for_room(student, room)
            return

    def _booking_request_for_room(self, student: Student, room: Room) -> None:
        """
        Collect booking details, review checkout, and confirm booking creation.

        The controller prepares a checkout quote first, then confirms the same
        request only after the student accepts the review screen.
        """
        while True:
            request = self._collect_booking_request(room)
            if request is None:
                return
            slot = cast(TimeSlot, request["slot"])
            use_package = cast(bool, request["use_package"])
            promo_code = cast(str, request["promo_code"])
            equipment_requested = cast(bool, request["equipment_requested"])
            try:
                quote = self.context.booking_controller.prepare_checkout(
                    student.account_id,
                    room.room_id,
                    slot,
                    use_package,
                    promo_code,
                    equipment_requested,
                )
            except (MSSRBError, ValueError) as error:
                self.renderer.error(str(error))
                self.renderer.options(["Modify booking request", "Back to room list"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return

            # The quote is for review only; confirm_booking below performs the
            # final availability check and CSV mutations.
            self._print_checkout_review(quote, request)
            self.renderer.options(["Modify booking request", "Cancel booking request", "Confirm checkout"])
            choice = self.renderer.option(3)
            if choice in {None, CHECKOUT_MODIFY_OPTION}:
                continue
            if choice == CHECKOUT_CANCEL_OPTION:
                print("Checkout cancelled. No booking or deduction was created.")
                return
            try:
                booking = self.context.booking_controller.confirm_booking(
                    student.account_id,
                    room.room_id,
                    slot,
                    use_package,
                    promo_code,
                    equipment_requested,
                )
            except (MSSRBError, ValueError) as error:
                self.renderer.error(str(error))
                self.renderer.options(["Modify booking request", "Back to room list"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return
            self.renderer.success(f"Booking confirmed: {booking.booking_id}")
            return

    def _collect_booking_request(self, room: Room) -> dict[str, object] | None:
        """
        Collect booking request fields with local validation and back options.

        Returns a request dictionary containing TimeSlot, package, promo, and
        equipment choices, or None when the student backs out.
        """
        while True:
            self.renderer.title(f"Booking Request - {room.room_name}")
            print(f"Opening hours: {self._opening_hours_label(room.room_id)}")
            while True:
                booking_date = self.renderer.prompt_value("Date YYYY-MM-DD or DD/MM/YYYY", parse_required_date)
                if booking_date is None:
                    return None
                try:
                    self._validate_booking_date_only(booking_date)
                    break
                except ValidationError as error:
                    self.renderer.error(str(error))
                    self.renderer.options(["Re-enter date", "Back to room list"])
                    choice = self.renderer.option(2)
                    if choice != 1:
                        return None
            start_time = self.renderer.prompt_value("Start time HH:MM", parse_required_time)
            if start_time is None:
                return None
            try:
                start_only_slot = TimeSlot(booking_date, start_time, Decimal("0.5"))
                self.context.booking_controller.validate_booking_window(start_only_slot, room.room_type)
            except ValidationError as error:
                self.renderer.error(str(error))
                self.renderer.options(["Re-enter date/time", "Back to room list"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return None
            duration = self.renderer.prompt_value(
                "Duration hours (0.5 increments)",
                lambda value: self._parse_booking_duration(value, room),
            )
            if duration is None:
                return None
            slot = TimeSlot(booking_date, start_time, duration)
            try:
                self.context.booking_controller.validate_booking_window(slot, room.room_type)
            except ValidationError as error:
                self.renderer.error(str(error))
                self.renderer.options(["Re-enter date/time", "Back to room list"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return None
            while True:
                use_package = self.renderer.yes_no_or_back("Use available small-room package hours if eligible?")
                if use_package is None:
                    return None
                if use_package and room.room_type != RoomType.SMALL:
                    self.renderer.error("Package hours can only be used for small room bookings.")
                    continue
                break
            promo_code = self.renderer.choice_or_back("Promo code (blank if none)")
            if promo_code is None:
                return None
            equipment = self.renderer.yes_no_or_back("Request additional equipment bundle with AUD 100 deposit?")
            if equipment is None:
                return None
            return {
                "slot": slot,
                "use_package": use_package,
                "promo_code": promo_code,
                "equipment_requested": equipment,
            }

    def _parse_booking_duration(self, value: str, room: Room) -> Decimal:
        """
        Parse and validate booking duration for the selected room type.

        Returns a Decimal duration after controller validation.
        """
        duration = parse_decimal(value)
        self.context.booking_controller.validate_booking_duration(duration, room.room_type)
        return duration

    def _validate_booking_date_only(self, booking_date) -> None:
        """
        Reject dates that can be ruled out before asking for time/duration.

        The booking_date parameter is passed to the controller's date rule.
        """
        self.context.booking_controller.validate_booking_date(booking_date)

    def _print_checkout_review(self, quote, request: dict[str, object]) -> None:
        """
        Print checkout details before any booking or payment mutation.

        The quote contains calculated charges, and request supplies the selected
        TimeSlot for display.
        """
        slot = cast(TimeSlot, request["slot"])
        self.renderer.title("Checkout Review")
        print(f"Room: {quote.room.room_name} ({quote.room.room_type.value.title()})")
        print(f"Room ID: {quote.room.room_id}")
        print(f"Location: {quote.room.building}, {quote.room.location}")
        print(f"Opening hours: {self._opening_hours_label(quote.room.room_id)}")
        print(f"Date/time: {slot.date.isoformat()} {slot.start_time.isoformat(timespec='minutes')}")
        print(f"Duration: {slot.duration_hours} hours")
        print(f"Hourly rate: {format_money(quote.room.hourly_rate)}")
        print(f"Room charge: {format_money(quote.room_charge)}")
        print(f"Package hours applied: {quote.package_hours_applied}")
        print(f"Promo discount: {format_money(quote.promo_discount)}")
        print(f"Equipment deposit: {format_money(quote.equipment_deposit)}")
        print(f"Final amount due: {format_money(quote.total_due)}")

    def _cancel_booking(self, student: Student) -> None:
        """
        Cancel a selected booking only after review and confirmation.

        The student parameter identifies which confirmed bookings can be listed
        and cancelled.
        """
        bookings = self._cancellable_bookings(student)
        self.renderer.title("Cancel Booking")
        if not bookings:
            print("No upcoming confirmed bookings can be cancelled.")
            return
        self._print_numbered_bookings(bookings)
        choice = self.renderer.option(len(bookings), "Choose a booking to cancel")
        if choice is None:
            return
        booking = bookings[choice - 1]
        # Preview makes refund, package restoration, and conduct effects clear
        # before the service mutates booking and transaction records.
        preview = self.context.booking_controller.preview_cancellation(student.account_id, booking.booking_id)
        self._print_cancellation_review(preview)
        confirmed = self.renderer.yes_no_or_back("Confirm cancellation?")
        if not confirmed:
            print("Cancellation cancelled. No booking, refund, strike, ban, package, or deposit record was changed.")
            return
        result = self.context.booking_controller.cancel_booking(student.account_id, booking.booking_id)
        print(f"Cancelled booking {booking.booking_id}.")
        print(f"Late cancellation: {result['is_late']}")
        print(f"Cash refund: {format_money(result['cash_refund'])}")
        print(f"Equipment deposit refund: {format_money(result['deposit_refund'])}")
        print(f"Package hours restored: {result['package_hours_restored']}")
        if result["strike"]:
            print("One late-cancellation strike was recorded.")
        if result["ban"]:
            print(f"Booking ban started until {result['ban'].end_date.isoformat()}.")

    def _cancellable_bookings(self, student: Student):
        """
        Return upcoming confirmed bookings suitable for the cancel flow.

        The student parameter supplies the account ID used by the booking
        controller.
        """
        return self.context.booking_controller.list_cancellable_bookings(student.account_id)

    def _print_numbered_bookings(self, bookings) -> None:
        """
        Print bookings with numbers so students do not type booking IDs.

        The bookings iterable is displayed in the order provided.
        """
        rows = []
        for index, booking in enumerate(bookings, start=1):
            rows.append(
                [
                    index,
                    booking.booking_id,
                    self._room_label(booking.room_id),
                    booking.time_slot.date,
                    booking.time_slot.start_time.isoformat(timespec="minutes"),
                    f"{booking.time_slot.duration_hours}h",
                    booking.status.value,
                ]
            )
        self._print_table(["#", "Booking ID", "Room", "Date", "Time", "Duration", "Status"], rows)

    def _print_cancellation_review(self, preview: dict[str, object]) -> None:
        """
        Print cancellation consequences before mutating records.

        The preview dictionary comes from the controller and includes estimated
        refund, package, strike, and ban effects.
        """
        booking = cast(Booking, preview["booking"])
        cash_refund = cast(Decimal, preview["cash_refund"])
        deposit_refund = cast(Decimal, preview["deposit_refund"])
        self.renderer.title("Cancellation Review")
        print(f"Booking: {booking.booking_id}")
        print(f"Room: {self._room_label(booking.room_id)}")
        print(f"Date/time: {booking.time_slot.date} {booking.time_slot.start_time.isoformat(timespec='minutes')}")
        print(f"Duration: {booking.time_slot.duration_hours}h")
        print(f"Late cancellation: {preview['is_late']}")
        print(f"Estimated cash refund: {format_money(cash_refund)}")
        print(f"Estimated equipment deposit refund: {format_money(deposit_refund)}")
        print(f"Estimated package hours restored: {preview['package_hours_restored']}")
        if preview["will_create_strike"]:
            print("Warning: confirming this cancellation will record one late-cancellation strike.")
        if preview["will_create_ban"]:
            print("Warning: this cancellation is expected to trigger a booking ban.")

    def _add_funds(self, student: Student) -> None:
        """
        Collect and record an internal funds top-up with local retry/back handling.

        The student parameter supplies the account that receives the internal
        balance increase.
        """
        while True:
            amount = self.renderer.prompt_value("Top-up amount", parse_decimal)
            if amount is None:
                return
            try:
                transaction = self.context.funds_controller.top_up(student.account_id, amount)
            except MSSRBError as error:
                self.renderer.error(str(error))
                self.renderer.options(["Re-enter top-up amount", "Back to Student Menu"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return
            self.renderer.success(f"Top-up recorded. New balance: {format_money(transaction.balance_after)}")
            return

    def _purchase_package(self, student: Student) -> None:
        """
        Purchase the fixed small-room package after user confirmation.

        The student parameter identifies the account whose balance and package
        records are updated by the funds controller.
        """
        profile = self.context.student_controller.profile(student.account_id)
        self.renderer.title("Purchase Small-Room Package")
        print(f"Package: {PACKAGE_HOURS} small-room hours")
        print(f"Price: {format_money(PACKAGE_PRICE)}")
        print(f"Current balance: {format_money(profile.balance)}")
        confirmed = self.renderer.yes_no_or_back("Confirm package purchase?")
        if not confirmed:
            print("Package purchase cancelled. No balance or package record was changed.")
            return
        package = self.context.funds_controller.purchase_package(student.account_id)
        self.renderer.success(f"Package purchased: {package.hours_remaining} small-room hours available.")

    def _history(self, student: Student) -> None:
        """
        Print booking, money, package, strike, and ban history.

        The student parameter supplies the account ID for each history query.
        """
        self._print_bookings(student)
        self._print_money_history(student)
        self._print_package_usage(student)
        self._print_conduct_history(student)

    def _print_bookings(self, student: Student) -> None:
        """
        Print bookings in a compact terminal-friendly format.

        The student parameter supplies the account ID used to list bookings.
        """
        print("\nBookings")
        bookings = self.context.booking_controller.list_student_bookings(student.account_id)
        if not bookings:
            print("No bookings found.")
            return
        self._print_numbered_bookings(bookings)

    def _print_money_history(self, student: Student) -> None:
        """
        Print internal balance transaction history.

        The student parameter supplies the account ID used to list
        transactions.
        """
        print("\nMoney history")
        transactions = self.context.student_controller.transactions(student.account_id)
        if not transactions:
            print("No money transactions found.")
            return
        rows = [
            [
                tx.occurred_at.isoformat(sep=" ", timespec="seconds"),
                tx.transaction_type.value,
                tx.amount,
                tx.balance_after,
            ]
            for tx in transactions
        ]
        self._print_table(["Occurred at", "Type", "Amount", "Balance after"], rows)

    def _print_package_usage(self, student: Student) -> None:
        """
        Print small-room package purchase and remaining-hour records.

        The student parameter supplies the account ID used to list packages.
        """
        print("\nPackage usage")
        packages = self.context.student_controller.packages(student.account_id)
        if not packages:
            print("No package purchases found.")
            return
        rows = [
            [
                index,
                package.package_id,
                f"{package.hours_remaining}/{package.purchased_hours}",
                package.purchased_at.date().isoformat(),
            ]
            for index, package in enumerate(packages, start=1)
        ]
        self._print_table(["#", "Package ID", "Hours remaining", "Purchased"], rows)

    def _print_conduct_history(self, student: Student) -> None:
        """
        Print conduct strikes and booking-ban history.

        The student parameter supplies the account ID used to list strikes and
        bans.
        """
        print("\nStrikes and bans")
        strikes = self.context.student_controller.strikes(student.account_id)
        bans = self.context.student_controller.bans(student.account_id)
        if not strikes and not bans:
            print("No strikes or bans found.")
            return
        if strikes:
            print("Strike records")
            strike_rows = [
                [
                    strike.occurred_at.isoformat(sep=" ", timespec="seconds"),
                    strike.strike_type.value,
                    strike.reason,
                ]
                for strike in strikes
            ]
            self._print_table(["Occurred at", "Type", "Reason"], strike_rows)
        if bans:
            print("Ban records")
            self._print_table(
                ["Status", "Reason", "Started", "Expires", "Booking access"],
                [self._ban_record_row(ban) for ban in bans],
            )

    def _booking_access_rows(self, bans: list[BookingBan]) -> list[list[object]]:
        """Return current booking access rows for profile and wallet tables."""
        active_ban = self._current_active_ban(bans)
        if active_ban is None:
            return [["Booking status", "ACTIVE"]]
        return [
            ["Booking status", f"BANNED until {active_ban.end_date.isoformat()}"],
            ["Ban status", active_ban.status.value],
            ["Ban reason", active_ban.reason],
            ["Ban started", active_ban.start_date.isoformat()],
            ["Ban expires", active_ban.end_date.isoformat()],
            ["Booking access reactivates", active_ban.end_date.isoformat()],
        ]

    @staticmethod
    def _current_active_ban(bans: list[BookingBan]) -> BookingBan | None:
        """Return the latest active booking ban, if one exists."""
        active_bans = [ban for ban in bans if ban.status == BanStatus.ACTIVE]
        if not active_bans:
            return None
        return sorted(active_bans, key=lambda ban: (ban.end_date, ban.start_date, ban.ban_id))[-1]

    def _ban_record_row(self, ban: BookingBan) -> list[object]:
        """Return one booking-ban row for table output."""
        reactivation_label = (
            "Reactivates "
            if ban.status == BanStatus.ACTIVE
            else "Reactivated "
        )
        return [
            ban.status.value,
            ban.reason,
            ban.start_date.isoformat(),
            ban.end_date.isoformat(),
            f"{reactivation_label}{ban.end_date.isoformat()}",
        ]

    @staticmethod
    def _print_table(headers: list[str], rows: list[list[object]]) -> None:
        """Print a simple ASCII table without third-party dependencies."""
        string_rows = [[str(cell) for cell in row] for row in rows]
        widths = [
            max([len(headers[index])] + [len(row[index]) for row in string_rows])
            for index in range(len(headers))
        ]
        border = "+" + "+".join("-" * (width + 2) for width in widths) + "+"
        header = (
            "| "
            + " | ".join(headers[index].ljust(widths[index]) for index in range(len(headers)))
            + " |"
        )
        print(border)
        print(header)
        print(border)
        for row in string_rows:
            print("| " + " | ".join(row[index].ljust(widths[index]) for index in range(len(headers))) + " |")
        print(border)

    def _room_label(self, room_id: str) -> str:
        """
        Return a readable room label while tolerating archived room IDs.

        If the room lookup fails, the raw room_id is returned.
        """
        try:
            room, _ = self.context.room_controller.room_details(room_id)
            return f"{room.room_id} - {room.room_name}"
        except MSSRBError:
            return room_id

    def _opening_hours_label(self, room_id: str) -> str:
        """
        Return a terminal-friendly opening-hours label for a room.

        The room_id is resolved through the room controller, with a fallback for
        missing opening-hour data.
        """
        try:
            _, opening_hours = self.context.room_controller.room_details(room_id)
        except MSSRBError:
            return "No opening hours recorded"
        return format_opening_hours(opening_hours)

    @staticmethod
    def _package_usage_label(index: int, package) -> str:
        """
        Return a display label that identifies the package row.

        The index parameter is the display number, and package supplies the
        remaining and purchased hour values.
        """
        purchased_on = package.purchased_at.date().isoformat()
        return (
            f"Small-room package {index} ({package.package_id}): "
            f"{package.hours_remaining}/{package.purchased_hours} "
            f"hours remaining | purchased {purchased_on}"
        )

    @staticmethod
    def _format_opening_hours(opening_hours) -> str:
        """
        Format opening-hour rows for terminal display.

        The opening_hours parameter is passed to the shared boundary formatter.
        """
        return format_opening_hours(opening_hours)
