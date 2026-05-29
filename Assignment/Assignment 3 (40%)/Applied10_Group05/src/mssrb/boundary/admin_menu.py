"""
Provide the admin terminal boundary for MSSRB.

The menu exposes room management and booking status workflows while services
enforce the limits on prices, student accounts, payments, and equipment stock.
"""

import textwrap
from datetime import time
from decimal import Decimal
from typing import cast

from mssrb.boundary.menu_renderer import MenuRenderer, format_opening_hours, parse_decimal
from mssrb.entity.admin import Admin
from mssrb.entity.booking import Booking
from mssrb.entity.enums import BookingStatus, RoomType
from mssrb.entity.opening_hours import OpeningHours
from mssrb.entity.room import Room
from mssrb.util.constants import DAYS_PER_WEEK, ROOM_TYPE_CAPACITY, ROOM_TYPE_PRICES
from mssrb.util.exceptions import MSSRBError, ValidationError
from mssrb.util.money import format_money
from mssrb.validator.room_validator import RoomValidator

REENTER_OPENING_HOURS_OPTION = 1
CHOOSE_ANOTHER_ROOM_OPTION = 2


class AdminMenu:
    """
    Run admin-facing terminal workflows.

    The boundary collects admin input and delegates all business decisions to
    AdminController and service-layer rules.
    """

    def __init__(self, context, renderer: MenuRenderer) -> None:
        """
        Initialize the admin boundary with shared app context and renderer.

        The context supplies controllers used by the menu, and renderer handles
        the terminal prompts and feedback messages.
        """
        self.context = context
        self.renderer = renderer

    def run(self, admin: Admin) -> None:
        """
        Display the admin menu until the admin logs out.

        The admin parameter is used for the menu heading and role-specific
        workflows. This method prints terminal screens and does not return a
        value.
        """
        while True:
            self.renderer.title(f"Admin Menu - {admin.email}")
            self.renderer.options(
                [
                    "View rooms",
                    "Create room",
                    "Update standard equipment",
                    "Update opening hours",
                    "Delete room",
                    "View bookings",
                    "Check in booking",
                    "Check out booking",
                    "Mark booking no-show",
                    "Confirm show / revert no-show",
                    "Log out",
                ]
            )
            choice = self.renderer.choice()
            try:
                if choice == "1":
                    self._rooms()
                elif choice == "2":
                    self._create_room()
                elif choice == "3":
                    self._update_equipment()
                elif choice == "4":
                    self._update_opening_hours()
                elif choice == "5":
                    self._delete_room()
                elif choice == "6":
                    self._bookings()
                elif choice == "7":
                    self._check_in()
                elif choice == "8":
                    self._check_out()
                elif choice == "9":
                    self._mark_no_show()
                elif choice == "10":
                    self._confirm_show()
                elif choice == "11":
                    return
                else:
                    self.renderer.error("Invalid menu option.")
            except (MSSRBError, ValueError) as error:
                self.renderer.error(str(error))
            self.renderer.pause()

    def _rooms(self) -> None:
        """
        Print the active room catalogue with numbered rows and fixed prices.

        Room data is read through the admin controller and printed for the
        current terminal session.
        """
        rooms = self.context.admin_controller.list_rooms()
        if not rooms:
            print("No active rooms found.")
            return
        self._print_room_options(rooms)

    def _create_room(self) -> None:
        """
        Collect room details with local retry/back handling before creation.

        The room is written through the admin controller only after the review
        screen is confirmed.
        """
        while True:
            values = self._collect_room_details()
            if values is None:
                return
            self._print_create_room_review(values)
            confirmed = self.renderer.yes_no_or_back("Confirm and create this room record?")
            if not confirmed:
                print("Room creation cancelled. No room record was created.")
                return
            try:
                open_time = cast(time, values["open_time"])
                close_time = cast(time, values["close_time"])
                hours = [
                    OpeningHours("", weekday, open_time, close_time)
                    for weekday in range(DAYS_PER_WEEK)
                ]
                room = self.context.admin_controller.create_room(
                    cast(str, values["room_name"]),
                    cast(str, values["building"]),
                    cast(str, values["location"]),
                    cast(RoomType, values["room_type"]),
                    cast(int, values["capacity"]),
                    cast(str, values["characteristics"]),
                    hours,
                )
            except MSSRBError as error:
                self.renderer.error(str(error))
                self.renderer.options(["Re-enter room details", "Back to Admin Menu"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return
            self.renderer.success(f"Room created: {room.room_id}. Price remains fixed by room type.")
            return

    def _update_equipment(self) -> None:
        """
        Update only the standard equipment description for a selected room.

        The selected room and new equipment text are confirmed before the
        controller updates CSV-backed room data.
        """
        while True:
            room = self._select_room("Update Standard Equipment - Choose Room")
            if room is None:
                return
            print(f"Current standard equipment: {room.standard_equipment}")
            equipment = self.renderer.choice_or_back("New standard equipment description")
            if equipment is None:
                return
            print(f"Room: {self._room_label(room)}")
            print(f"Old equipment: {room.standard_equipment}")
            print(f"New equipment: {equipment}")
            confirmed = self.renderer.yes_no_or_back("Save equipment update?")
            if not confirmed:
                print("Equipment update cancelled. No room record was changed.")
                return
            try:
                self.context.admin_controller.update_standard_equipment(room.room_id, equipment)
            except MSSRBError as error:
                self.renderer.error(str(error))
                self.renderer.options(["Choose another room", "Back to Admin Menu"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return
            self.renderer.success("Standard equipment description updated. Room price was not changed.")
            return

    def _update_opening_hours(self) -> None:
        """
        Replace the same opening hours for all weekdays after conflict checks.

        The new daily interval is collected from admin input and sent to the
        controller, where booking conflicts are checked before CSV changes.
        """
        while True:
            room = self._select_room("Update Opening Hours - Choose Room")
            if room is None:
                return
            while True:
                _, current_hours = self.context.room_controller.room_details(room.room_id)
                print(f"Current opening hours: {format_opening_hours(current_hours)}")
                times = self._collect_opening_times()
                if times is None:
                    return
                open_time, close_time = times
                print(f"Room: {self._room_label(room)}")
                print(f"New daily opening hours: {self._format_time(open_time)}-{self._format_time(close_time)}")
                confirmed = self.renderer.yes_no_or_back("Save opening-hours update?")
                if not confirmed:
                    print("Opening-hours update cancelled. No room record was changed.")
                    return
                try:
                    hours = [
                        OpeningHours(room.room_id, weekday, open_time, close_time)
                        for weekday in range(DAYS_PER_WEEK)
                    ]
                    self.context.admin_controller.update_opening_hours(room.room_id, hours)
                except MSSRBError as error:
                    self.renderer.error(str(error))
                    self.renderer.options(["Re-enter opening hours", "Choose another room", "Back to Admin Menu"])
                    choice = self.renderer.option(3)
                    if choice == REENTER_OPENING_HOURS_OPTION:
                        continue
                    if choice == CHOOSE_ANOTHER_ROOM_OPTION:
                        break
                    return
                self.renderer.success("Opening hours updated.")
                return

    def _delete_room(self) -> None:
        """
        Soft-delete a selected room after an explicit confirmation.

        The controller refuses deletion when active or future bookings still
        depend on the room.
        """
        while True:
            room = self._select_room("Delete Room - Choose Room")
            if room is None:
                return
            self.renderer.title("Delete Room Review")
            self._print_room_summary(room)
            print("Warning: this removes the room from the active catalogue for future booking.")
            print("Safety check: deletion is refused if active or future bookings still depend on this room.")
            confirmed = self.renderer.yes_no_or_back("I have reviewed the room and want to continue with deletion")
            if not confirmed:
                print("Room deletion cancelled. No room record was changed.")
                return
            try:
                self.context.admin_controller.delete_room(room.room_id)
            except MSSRBError as error:
                self.renderer.error(str(error))
                self.renderer.options(["Choose another room", "Back to Admin Menu"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return
            self.renderer.success("Room deleted from active catalogue.")
            return

    def _bookings(self) -> None:
        """
        Print booking records sorted from nearest to farthest from now.

        Booking rows are read through the admin controller and displayed with
        numbered choices.
        """
        bookings = self._sorted_bookings(self.context.admin_controller.list_bookings())
        if not bookings:
            print("No bookings found.")
            return
        self._print_booking_options(bookings)

    def _check_in(self) -> None:
        """
        Select a confirmed booking and mark it checked in after confirmation.

        The booking status is changed through the admin controller only after
        the selected booking is reviewed.
        """
        while True:
            booking = self._select_booking(
                "Check In Booking - Choose Booking",
                {BookingStatus.CONFIRMED},
                "No confirmed bookings are available for check-in.",
            )
            if booking is None:
                return
            self._print_booking_review("Check-In Review", booking)
            confirmed = self.renderer.yes_no_or_back("Check in this booking?")
            if not confirmed:
                print("Check-in cancelled. No booking status was changed.")
                return
            try:
                self.context.admin_controller.check_in(booking.booking_id)
            except MSSRBError as error:
                self.renderer.error(str(error))
                self.renderer.options(["Choose another booking", "Back to Admin Menu"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return
            self.renderer.success("Booking checked in.")
            return

    def _check_out(self) -> None:
        """
        Select a checked-in booking and record deposit settlement details.

        Damage amount and description are collected only when the booking had
        an extra equipment bundle.
        """
        while True:
            booking = self._select_booking(
                "Check Out Booking - Choose Booking",
                {BookingStatus.CHECKED_IN},
                "No checked-in bookings are available for check-out. "
                "Use Check in booking first, or reset demo data to load the checkout example.",
            )
            if booking is None:
                return
            self._print_booking_review("Check-Out Review", booking)
            equipment_ok = True
            damage_amount = Decimal("0.00")
            damage_description = ""
            # Deposit settlement input is only needed for bookings that held
            # the extra equipment deposit in the first place.
            if booking.equipment_requested:
                equipment_response = self.renderer.yes_no_or_back("Equipment returned without damage?")
                if equipment_response is None:
                    return
                equipment_ok = equipment_response
                if not equipment_ok:
                    damage_value = self.renderer.prompt_value(
                        "Damage or retained deposit amount",
                        self._parse_non_negative_money,
                    )
                    if damage_value is None:
                        return
                    damage_amount = damage_value
                    description = self.renderer.choice_or_back(
                        "Damage or non-return description"
                    )
                    if description is None:
                        return
                    damage_description = description
            else:
                print("No additional equipment bundle was requested, so no deposit settlement input is needed.")
            confirmed = self.renderer.yes_no_or_back("Confirm check-out and deposit handling?")
            if not confirmed:
                print("Check-out cancelled. No booking, deposit, or transaction record was changed.")
                return
            try:
                self.context.admin_controller.check_out(
                    booking.booking_id,
                    equipment_ok,
                    damage_amount,
                    damage_description,
                )
            except MSSRBError as error:
                self.renderer.error(str(error))
                self.renderer.options(["Choose another booking", "Back to Admin Menu"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return
            self.renderer.success("Booking checked out and deposit handling recorded.")
            return

    def _mark_no_show(self) -> None:
        """
        Select a confirmed booking and record no-show outcomes after confirmation.

        Confirming this flow may update booking status, refunds, package hours,
        equipment deposit handling, strikes, and bans.
        """
        while True:
            booking = self._select_booking(
                "Mark Booking No-Show - Choose Booking",
                {BookingStatus.CONFIRMED},
                "No confirmed bookings are available for no-show marking.",
            )
            if booking is None:
                return
            self._print_booking_review("No-Show Review", booking)
            print("No-show processing applies the room-type forfeiture rule and refunds any held equipment deposit.")
            print("This records one no-show strike; three conduct strikes trigger a 90-day booking ban.")
            confirmed = self.renderer.yes_no_or_back("Mark this booking as no-show?")
            if not confirmed:
                print(
                    "No-show marking cancelled. No booking, refund, package, deposit, "
                    "or transaction record was changed."
                )
                return
            try:
                result = self.context.admin_controller.mark_no_show(booking.booking_id)
            except MSSRBError as error:
                self.renderer.error(str(error))
                self.renderer.options(["Choose another booking", "Back to Admin Menu"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return
            self.renderer.success("Booking marked as no-show.")
            print(f"Cash refund: {format_money(result['cash_refund'])}")
            print(f"Package hours restored: {result['package_hours_restored']}")
            print(f"Equipment deposit refund: {format_money(result['deposit_refund'])}")
            print(f"Strike recorded: {result['strike'].strike_type.value}")
            if result["ban"] is not None:
                print(f"Booking ban started until {result['ban'].end_date.isoformat()}.")
            return

    def _confirm_show(self) -> None:
        """
        Select a no-show booking and correct status/conduct records after confirmation.

        This flow reverses the no-show status and linked conduct records through
        the admin controller after the admin confirms the review screen.
        """
        while True:
            booking = self._select_booking(
                "Confirm Show - Choose No-Show Booking",
                {BookingStatus.NO_SHOW},
                "No no-show bookings are available for show confirmation.",
            )
            if booking is None:
                return
            self._print_booking_review("Confirm Show Review", booking)
            print("This changes the booking back to CONFIRMED and removes the linked no-show strike.")
            print("If the removed strike caused an active ban, the ban is removed when fewer than three strikes remain.")
            print("Financial audit rows from the no-show action are kept for traceability.")
            confirmed = self.renderer.yes_no_or_back("Confirm this booking as show?")
            if not confirmed:
                print("Show confirmation cancelled. No booking, strike, or ban record was changed.")
                return
            try:
                result = self.context.admin_controller.confirm_show(booking.booking_id)
            except MSSRBError as error:
                self.renderer.error(str(error))
                self.renderer.options(["Choose another booking", "Back to Admin Menu"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return
            self.renderer.success("Booking confirmed as show.")
            print(f"No-show strikes removed: {len(result['removed_strikes'])}")
            print(f"Active bans removed: {len(result['removed_bans'])}")
            return

    def _collect_room_details(self) -> dict[str, object] | None:
        """
        Collect create-room fields and validate dependent fields early.

        Returns a dictionary of room inputs, or None when the admin backs out.
        Capacity and opening-hour checks happen before the review screen.
        """
        self.renderer.title("Create Room")
        self._print_create_room_guide()
        room_name = self._required_text_or_back("Room name")
        if room_name is None:
            return None
        building = self._required_text_or_back("Building")
        if building is None:
            return None
        location = self._required_text_or_back("Location")
        if location is None:
            return None
        room_type = self.renderer.prompt_value("Room type SMALL/MEDIUM/LARGE", self._parse_room_type)
        if room_type is None:
            return None
        capacity = self.renderer.prompt_value(
            "Capacity",
            lambda value: self._parse_capacity_for_type(value, room_type),
        )
        if capacity is None:
            return None
        characteristics = self.renderer.choice_or_back(
            "(Optional) Characteristics / study-space notes (e.g. quiet room, natural light, writable wall)"
        )
        if characteristics is None:
            return None
        times = self._collect_opening_times()
        if times is None:
            return None
        open_time, close_time = times
        return {
            "room_name": room_name,
            "building": building,
            "location": location,
            "room_type": room_type,
            "capacity": capacity,
            "characteristics": characteristics,
            "open_time": open_time,
            "close_time": close_time,
        }

    def _print_create_room_guide(self) -> None:
        """
        Print a concise example so admins know what each room field means.

        The guide is display-only and does not return a value.
        """
        for line in self._create_room_example_lines():
            print(line)

    def _collect_opening_times(self) -> tuple[time, time] | None:
        """
        Collect a daily opening interval and validate that it closes later.

        Returns the open and close times, or None when the admin backs out.
        """
        while True:
            open_time = self.renderer.prompt_value("Open time HH:MM (same-day only)", self._parse_time)
            if open_time is None:
                return None
            close_time = self.renderer.prompt_value(
                "Close time HH:MM (same-day only, after open time)",
                self._parse_time,
            )
            if close_time is None:
                return None
            try:
                # Validate the pair together so the admin can re-enter both
                # times when the interval is not usable.
                RoomValidator.validate_opening_times(open_time, close_time)
            except ValidationError as error:
                self.renderer.error(str(error))
                self.renderer.options(["Re-enter opening hours", "Back to Admin Menu"])
                choice = self.renderer.option(2)
                if choice == 1:
                    continue
                return None
            return open_time, close_time

    def _required_text_or_back(self, prompt: str) -> str | None:
        """
        Prompt for required free text while preserving the local back command.

        The prompt parameter names the field. Returns stripped non-empty input
        from the renderer, or None when the admin backs out.
        """
        while True:
            value = self.renderer.choice_or_back(prompt)
            if value is None:
                return None
            if value:
                return value
            self.renderer.error(f"{prompt} is required.")

    def _select_room(self, title: str) -> Room | None:
        """
        Show active rooms as numbered options and return the chosen room.

        The title parameter is printed above the list. None is returned when no
        active rooms exist or the admin backs out.
        """
        rooms = self.context.admin_controller.list_rooms()
        self.renderer.title(title)
        if not rooms:
            print("No active rooms found.")
            return None
        self._print_room_options(rooms)
        choice = self.renderer.option(len(rooms), "Choose a room")
        if choice is None:
            return None
        return rooms[choice - 1]

    def _select_booking(
        self,
        title: str,
        statuses: set[BookingStatus] | None,
        empty_message: str,
    ) -> Booking | None:
        """
        Show bookings as numbered options and return the chosen booking.

        The optional statuses filter limits the list before display. None is
        returned when no matching booking is selected.
        """
        bookings = self._sorted_bookings(self.context.admin_controller.list_bookings(), statuses)
        self.renderer.title(title)
        if not bookings:
            print(empty_message)
            return None
        self._print_booking_options(bookings)
        choice = self.renderer.option(len(bookings), "Choose a booking")
        if choice is None:
            return None
        return bookings[choice - 1]

    def _sorted_bookings(
        self,
        bookings: list[Booking],
        statuses: set[BookingStatus] | None = None,
    ) -> list[Booking]:
        """
        Return bookings ordered by distance from the current system clock.

        The bookings list may be filtered by statuses before sorting.
        """
        return self.context.admin_controller.sorted_bookings(bookings, statuses)

    def _print_room_options(self, rooms: list[Room]) -> None:
        """
        Print numbered room rows with enough detail for admin selection.

        The rooms parameter is displayed in order and no value is returned.
        """
        for index, room in enumerate(rooms, start=1):
            print("-" * 88)
            print(f"[{index}] {room.room_id} - {room.room_name}")
            print(
                f"    Type: {room.room_type.value.title():<8}  "
                f"Capacity: {room.capacity:<3}  "
                f"Price: {format_money(room.hourly_rate)}/hr"
            )

            self._print_wrapped_field("Building", room.building)
            self._print_wrapped_field("Location", room.location)
            self._print_wrapped_field("Hours", self._opening_hours_label(room.room_id))
            self._print_wrapped_field("Equipment", room.standard_equipment)

            if room.characteristics:
                self._print_wrapped_field("Notes", room.characteristics)
        print("-" * 88)

    @staticmethod
    def _print_wrapped_field(label: str, value: object, width: int = 88) -> None:
        """
        Print one labelled field and wrap long values onto aligned lines.

        The label is printed once, value is converted to text, and width
        controls the wrapping limit.
        """
        text = str(value or "Not recorded")
        prefix = f"    {label:<9}: "
        continuation = " " * len(prefix)
        available_width = max(width - len(prefix), 20)

        lines = textwrap.wrap(text, width=available_width) or [""]

        print(prefix + lines[0])
        for line in lines[1:]:
            print(continuation + line)

    def _print_room_summary(self, room: Room) -> None:
        """
        Print a detailed single-room summary for review screens.

        The room parameter supplies the catalogue details shown to the admin.
        """
        print(self._room_summary(room))
        print(f"Characteristics: {room.characteristics or 'No extra characteristics recorded'}")

    def _print_booking_options(self, bookings: list[Booking]) -> None:
        """
        Print numbered booking rows so admins do not type booking IDs.

        The bookings parameter is displayed in order and no value is returned.
        """
        for index, booking in enumerate(bookings, start=1):
            print("-" * 88)
            print(f"[{index}] {booking.booking_id} - {booking.status.value}")

            self._print_wrapped_field("Student", booking.student_account_id)
            self._print_wrapped_field("Room", self._room_label_by_id(booking.room_id))
            self._print_wrapped_field("Start", self._booking_start_label(booking))
            self._print_wrapped_field("Duration", f"{booking.time_slot.duration_hours} hours")
            self._print_wrapped_field(
                "Equipment",
                "Additional equipment bundle requested"
                if booking.equipment_requested
                else "No additional equipment bundle requested",
            )
        print("-" * 88)

    def _print_booking_review(self, title: str, booking: Booking) -> None:
        """
        Print a booking review before an admin status mutation.

        The title labels the review screen, and booking supplies the details
        being confirmed.
        """
        self.renderer.title(title)
        print(self._booking_summary(booking))
        print(f"Booking ID: {booking.booking_id}")
        print(f"Student account: {booking.student_account_id}")
        print(f"Equipment bundle requested: {'Yes' if booking.equipment_requested else 'No'}")

    def _print_create_room_review(self, values: dict[str, object]) -> None:
        """
        Print create-room details before the room is persisted.

        The values dictionary comes from _collect_room_details and is display
        only at this point.
        """
        room_type = cast(RoomType, values["room_type"])
        open_time = cast(time, values["open_time"])
        close_time = cast(time, values["close_time"])
        self.renderer.title("Create Room Review")
        print(f"Name: {values['room_name']}")
        print(f"Building: {values['building']}")
        print(f"Location: {values['location']}")
        print(f"Type: {room_type.value.title()}")
        print(f"Capacity: {values['capacity']}")
        print(f"Characteristics: {values['characteristics'] or 'No extra characteristics recorded'}")
        print(
            f"Daily opening hours: {self._format_time(open_time)}-"
            f"{self._format_time(close_time)}"
        )
        print("Room price will be fixed automatically by room type.")

    @staticmethod
    def _create_room_example_lines() -> list[str]:
        """
        Return example input lines for the create-room screen.

        The returned strings are printed by _print_create_room_guide.
        """
        lines = [
            "Example room record:",
            "  Room name: LTB-G12 Focus Room",
            "  Building: Learning and Teaching Building",
            "  Location: Clayton Campus, Ground Floor",
            "  Room type: SMALL",
            "  Capacity: 2",
            "  Characteristics: Quiet room near library entrance",
            "  Opening hours: 08:00 to 22:00 (same-day interval)",
            "",
            "Room type rules:",
        ]
        for room_type in (RoomType.SMALL, RoomType.MEDIUM, RoomType.LARGE):
            low, high = ROOM_TYPE_CAPACITY[room_type]
            lines.append(
                f"  {room_type.value}: capacity {low}-{high}, "
                f"{format_money(ROOM_TYPE_PRICES[room_type])}/hr"
            )
        lines.extend(
            [
                "Note: price and default equipment are set automatically from the room type.",
                "",
            ]
        )
        return lines

    def _room_summary(self, room: Room) -> str:
        """
        Return a compact room summary for numbered lists and reviews.

        The room parameter is formatted with type, capacity, price, location,
        hours, and equipment.
        """
        return (
            f"{self._room_label(room)} | {room.room_type.value.title()} | capacity {room.capacity} | "
            f"{format_money(room.hourly_rate)}/hr | {room.building}, {room.location} | "
            f"hours: {self._opening_hours_label(room.room_id)} | equipment: {room.standard_equipment}"
        )

    def _room_label_by_id(self, room_id: str) -> str:
        """
        Return a readable room label while tolerating archived room IDs.

        If the room is no longer active, the raw room_id is returned.
        """
        for room in self.context.admin_controller.list_rooms():
            if room.room_id == room_id:
                return self._room_label(room)
        return room_id

    @staticmethod
    def _booking_start_label(booking: Booking) -> str:
        """
        Return a readable start date/time label for booking lists.

        The booking's TimeSlot date and start time are formatted without
        seconds.
        """
        return f"{booking.time_slot.date} {booking.time_slot.start_time.isoformat(timespec='minutes')}"

    def _booking_summary(self, booking: Booking) -> str:
        """
        Return a compact booking summary for admin selection screens.

        The booking parameter is formatted with student, room, time, duration,
        and status.
        """
        return (
            f"{booking.booking_id}: student {booking.student_account_id}, "
            f"{self._room_label_by_id(booking.room_id)}, "
            f"{self._booking_start_label(booking)}, {booking.time_slot.duration_hours}h, "
            f"{booking.status.value}"
        )

    @staticmethod
    def _room_label(room: Room) -> str:
        """
        Return the room ID and human-readable room name together.

        The room parameter is not looked up again.
        """
        return f"{room.room_id} - {room.room_name}"

    def _opening_hours_label(self, room_id: str) -> str:
        """
        Return a terminal-friendly opening-hours label for a room.

        The room_id is looked up through the room controller; missing data is
        shown as a readable fallback.
        """
        try:
            _, opening_hours = self.context.room_controller.room_details(room_id)
        except MSSRBError:
            return "No opening hours recorded"
        return format_opening_hours(opening_hours)

    @staticmethod
    def _format_time(value: time) -> str:
        """
        Format a time for terminal output without seconds.

        The value parameter is returned in HH:MM form.
        """
        return value.isoformat(timespec="minutes")

    @staticmethod
    def _parse_room_type(value: str) -> RoomType:
        """
        Parse a required room type for room creation.

        The value parameter is matched case-insensitively against RoomType.
        """
        try:
            return RoomType(value.strip().upper())
        except ValueError as exc:
            raise ValidationError("Room type must be SMALL, MEDIUM, or LARGE.") from exc

    @staticmethod
    def _parse_capacity_for_type(value: str, room_type: RoomType) -> int:
        """
        Parse and validate capacity against the selected room type.

        Returns the parsed integer capacity when it fits the room_type rule.
        """
        try:
            capacity = int(value.strip())
        except ValueError as exc:
            raise ValidationError("Capacity must be a whole number.") from exc
        RoomValidator.validate_capacity(room_type, capacity)
        return capacity

    @staticmethod
    def _parse_time(value: str) -> time:
        """
        Parse an admin-entered HH:MM clock time.

        Returns a time object or raises ValidationError for invalid text.
        """
        cleaned = value.strip()
        if cleaned.count(":") != 1:
            raise ValidationError("Time must use HH:MM format.")
        try:
            parsed = time.fromisoformat(cleaned)
        except ValueError as exc:
            raise ValidationError("Time must use HH:MM format.") from exc
        return parsed

    @staticmethod
    def _parse_non_negative_money(value: str) -> Decimal:
        """
        Parse a non-negative money amount for equipment damage settlement.

        Returns a Decimal amount and rejects negative values.
        """
        amount = parse_decimal(value)
        if amount < Decimal("0.00"):
            raise ValidationError("Damage amount cannot be negative.")
        return amount
