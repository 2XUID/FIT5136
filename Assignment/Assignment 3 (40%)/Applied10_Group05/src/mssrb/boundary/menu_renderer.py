"""
Provide terminal rendering and simple input parsing helpers.

The renderer keeps user interaction consistent across menus. Parsing helpers
convert terminal strings into domain input types before controllers are called.
"""

from collections.abc import Callable
from datetime import date, time
from decimal import Decimal, InvalidOperation
from getpass import getpass
from typing import TypeVar

from mssrb.entity.enums import RoomType
from mssrb.util.constants import DAYS_PER_WEEK
from mssrb.util.exceptions import MSSRBError, ValidationError

T = TypeVar("T")
BACK_COMMANDS = {"0", "b", "back"}
HHMM_INPUT_LENGTH = 5
HHMM_SEPARATOR_INDEX = 2


def is_back_command(value: str) -> bool:
    """
    Return True when the terminal input requests a local back action.

    The value is trimmed and matched case-insensitively against the shared
    back commands used by boundary prompts.
    """
    return value.strip().lower() in BACK_COMMANDS


class MenuRenderer:
    """
    Render simple terminal titles, options, prompts, and feedback messages.

    This boundary helper keeps menu input and output consistent while the
    calling menus decide which controller action to run.
    """

    def title(self, text: str) -> None:
        """
        Print a section title.

        The text parameter is displayed between simple separators.
        """
        print(f"\n=== {text} ===")

    def options(self, options: list[str]) -> None:
        """
        Print numbered menu options.

        Each option string is printed with a 1-based number.
        """
        for index, option in enumerate(options, start=1):
            print(f"{index}. {option}")

    def choice(self, prompt: str = "Choose an option: ") -> str:
        """
        Read and trim a terminal input string.

        The prompt is shown to the user, and the stripped input text is
        returned.
        """
        return input(prompt).strip()

    def choice_or_back(self, prompt: str) -> str | None:
        """
        Read text input and return None when the user requests to go back.

        The prompt text is extended with the accepted back commands.
        """
        value = self.choice(f"{prompt} (0/B/back to return): ")
        if is_back_command(value):
            return None
        return value

    def secret_or_back(self, prompt: str) -> str | None:
        """
        Read hidden text input and return None when the user requests back.

        The prompt is used with getpass so passwords are not echoed.
        """
        value = getpass(f"{prompt} (0/B/back to return): ").strip()
        if is_back_command(value):
            return None
        return value

    def pause(self) -> None:
        """
        Wait for the user before returning to a menu.

        This is used after messages so the terminal output stays readable.
        """
        input("\nPress Enter to continue...")

    def error(self, message: str) -> None:
        """
        Print a user-facing error message.

        The message should already be suitable for terminal display.
        """
        print(f"Error: {message}")

    def success(self, message: str) -> None:
        """
        Print a user-facing success message.

        The message should describe the action that just completed.
        """
        print(f"Success: {message}")

    def yes_no(self, prompt: str) -> bool:
        """
        Return True only for a lower-case or upper-case 'y' answer.

        The prompt text is followed by a y/n hint.
        """
        return input(f"{prompt} (y/n): ").strip().lower() == "y"

    def yes_no_or_back(self, prompt: str) -> bool | None:
        """
        Prompt for yes/no with a local back option.

        Returns True for yes, False for no, and None when the user backs out.
        """
        while True:
            value = self.choice(f"{prompt} (y/n, 0/B/back to return): ")
            if is_back_command(value):
                return None
            if value.lower() == "y":
                return True
            if value.lower() == "n":
                return False
            self.error("Enter y, n, or 0/B/back.")

    def prompt_value(self, prompt: str, parser: Callable[[str], T]) -> T | None:
        """
        Prompt until parser accepts the value or the user requests back.

        The parser receives the raw input string and returns the parsed value.
        Validation errors are shown before asking again.
        """
        while True:
            value = self.choice_or_back(prompt)
            if value is None:
                return None
            try:
                return parser(value)
            except (MSSRBError, ValueError) as error:
                self.error(str(error))

    def prompt_secret(self, prompt: str, parser: Callable[[str], T]) -> T | None:
        """
        Prompt for hidden text until parser accepts it or the user goes back.

        The parser receives the hidden input string and returns the parsed
        value, or None is returned when the user backs out.
        """
        while True:
            value = self.secret_or_back(prompt)
            if value is None:
                return None
            try:
                return parser(value)
            except (MSSRBError, ValueError) as error:
                self.error(str(error))

    def option(self, max_option: int, prompt: str = "Choose an option") -> int | None:
        """
        Prompt for a numbered option with a local back option.

        The max_option parameter sets the allowed 1-based range. Returns the
        selected number, or None when the user backs out.
        """
        while True:
            value = self.choice(f"{prompt} (1-{max_option}, 0/B/back to return): ")
            if is_back_command(value):
                return None
            try:
                parsed = int(value)
            except ValueError:
                self.error(f"Enter a number from 1 to {max_option}, or 0/B/back.")
                continue
            if 1 <= parsed <= max_option:
                return parsed
            self.error(f"Enter a number from 1 to {max_option}, or 0/B/back.")


def parse_decimal(value: str) -> Decimal:
    """
    Parse a Decimal value from terminal input.

    The input string is stripped before parsing. A ValueError is raised when it
    is not a valid decimal number.
    """
    try:
        return Decimal(value.strip())
    except (InvalidOperation, ValueError) as exc:
        raise ValueError("Enter a valid number.") from exc


def parse_optional_room_type(value: str) -> RoomType | None:
    """
    Parse an optional room type filter from terminal input.

    Blank input returns None. Otherwise the value must match a RoomType value.
    """
    if not value.strip():
        return None
    try:
        return RoomType(value.strip().upper())
    except ValueError as exc:
        raise ValidationError("Room type must be SMALL, MEDIUM, LARGE, or blank.") from exc


def parse_optional_positive_int(value: str, field_name: str) -> int | None:
    """
    Parse an optional positive integer filter from terminal input.

    The field_name parameter is used in validation messages. Blank input
    returns None.
    """
    if not value.strip():
        return None
    try:
        parsed = int(value.strip())
    except ValueError as exc:
        raise ValidationError(f"{field_name} must be a whole number or blank.") from exc
    if parsed <= 0:
        raise ValidationError(f"{field_name} must be greater than 0.")
    return parsed


def parse_optional_date(value: str) -> date | None:
    """
    Parse an optional date filter from YYYY-MM-DD or DD/MM/YYYY input.

    Blank input returns None; non-blank input is parsed as a required date.
    """
    if not value.strip():
        return None
    return parse_required_date(value)


def parse_required_date(value: str) -> date:
    """
    Parse a required date from YYYY-MM-DD or DD/MM/YYYY terminal input.

    Returns a date object or raises ValidationError for blank or invalid input.
    """
    cleaned = value.strip()
    if not cleaned:
        raise ValidationError("Date is required.")
    try:
        return date.fromisoformat(cleaned)
    except ValueError:
        pass
    # Keep both formats because users may copy ISO dates or enter DD/MM/YYYY.
    try:
        day, month, year = cleaned.split("/")
        return date(int(year), int(month), int(day))
    except ValueError as exc:
        raise ValidationError("Date must use YYYY-MM-DD or DD/MM/YYYY format.") from exc


def parse_required_time(value: str) -> time:
    """
    Parse a required HH:MM time value from terminal input.

    Returns a time object or raises ValidationError when the format is invalid.
    """
    cleaned = value.strip()
    if len(cleaned) != HHMM_INPUT_LENGTH or cleaned[HHMM_SEPARATOR_INDEX] != ":":
        raise ValidationError("Start time must use HH:MM format.")
    try:
        return time.fromisoformat(cleaned)
    except ValueError as exc:
        raise ValidationError("Start time must use HH:MM format.") from exc


def format_opening_hours(opening_hours) -> str:
    """
    Format opening-hour rows for terminal display.

    The opening_hours iterable is turned into one readable label, using a
    compact daily format when all seven days share the same hours.
    """
    if not opening_hours:
        return "No opening hours recorded"
    ranges = {
        (
            item.open_time.isoformat(timespec="minutes"),
            item.close_time.isoformat(timespec="minutes"),
        )
        for item in opening_hours
    }
    if len(ranges) == 1 and len(opening_hours) == DAYS_PER_WEEK:
        open_time, close_time = next(iter(ranges))
        return f"Daily {open_time}-{close_time}"
    weekday_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    return "; ".join(
        f"{weekday_names[item.weekday]} {item.open_time.isoformat(timespec='minutes')}-"
        f"{item.close_time.isoformat(timespec='minutes')}"
        for item in sorted(opening_hours, key=lambda hours: hours.weekday)
    )
