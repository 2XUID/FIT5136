"""
Provide account validation rules for the MSSRB terminal application.

This validator centralises student and admin account checks so registration,
login seed creation, and future account workflows apply the same student ID,
email, password, and phone requirements from the current baseline.
"""

import re

from mssrb.util.constants import PASSWORD_MIN_LENGTH, STUDENT_ID_DIGITS
from mssrb.util.exceptions import ValidationError


class AccountValidator:
    """
    Validate account fields before account entities are persisted.

    The system supports only student self-registration and seeded/admin-created
    admin accounts; unsupported account roles are rejected by the service layer.
    """

    @staticmethod
    def validate_student_email(email: str) -> None:
        """
        Validate that a student account uses the Monash student email domain.

        The email parameter must be non-empty and end with the student Monash
        domain. ValidationError is raised when it does not match.
        """
        if not email or not email.endswith("@student.monash.edu"):
            raise ValidationError("Student email must use @student.monash.edu.")

    @staticmethod
    def validate_admin_email(email: str) -> None:
        """
        Validate that an admin account uses a non-student Monash email domain.

        The email parameter must use a staff-style Monash domain and must not
        be a student email. ValidationError is raised when it is invalid.
        """
        if not email or not email.endswith("@monash.edu") or email.endswith("@student.monash.edu"):
            raise ValidationError("Admin email must use a Monash staff-style @monash.edu address.")

    @staticmethod
    def normalize_student_id(student_id: str) -> str:
        """
        Validate and normalise the MSSRB student ID input.

        The client baseline confirms uniqueness but does not provide a formal
        Monash student ID specification. The terminal prototype uses an
        eight-digit numeric ID so invalid text can be rejected before the final
        registration submission.

        The student_id parameter is stripped before checking. The cleaned
        eight-digit value is returned for entity creation and CSV storage.
        """
        AccountValidator.validate_required(student_id, "Student ID")
        cleaned = student_id.strip()
        if not cleaned.isdigit() or len(cleaned) != STUDENT_ID_DIGITS:
            raise ValidationError(f"Student ID must be exactly {STUDENT_ID_DIGITS} digits.")
        return cleaned

    @staticmethod
    def validate_student_id(student_id: str) -> None:
        """
        Validate that a student ID matches the MSSRB 8-digit input rule.

        The student_id parameter must match the same eight-digit rule used by
        normalize_student_id. ValidationError is raised when it is invalid.
        """
        AccountValidator.normalize_student_id(student_id)

    @staticmethod
    def validate_password(password: str) -> None:
        """
        Validate the confirmed password policy.

        Passwords require at least eight characters, one uppercase letter, and
        one number. A special character is not required by the current
        requirement baseline.
        ValidationError is raised when the password parameter breaks a rule.
        """
        if len(password) < PASSWORD_MIN_LENGTH:
            raise ValidationError(f"Password must be at least {PASSWORD_MIN_LENGTH} characters.")
        if not any(char.isupper() for char in password):
            raise ValidationError("Password must include at least one uppercase letter.")
        if not any(char.isdigit() for char in password):
            raise ValidationError("Password must include at least one number.")

    @staticmethod
    def validate_required(value: str, label: str) -> None:
        """
        Reject blank text fields before trimming and persistence.

        The value parameter is the submitted text, and label is used in the
        error message. ValidationError is raised when the trimmed value is
        empty.
        """
        if not value or not value.strip():
            raise ValidationError(f"{label} is required.")

    @staticmethod
    def normalize_phone(phone: str) -> str:
        """
        Validate and normalise an Australian mobile or fixed-line phone number.

        The phone parameter may be a mobile or fixed-line number with optional
        spaces, dashes, brackets, or +61 notation. The returned value is the
        domestic 10-digit form used in CSV storage.
        """
        AccountValidator.validate_required(phone, "Phone number")
        compact = re.sub(r"[\s\-()]", "", phone.strip())
        if compact.startswith("+61"):
            compact = "0" + compact[3:]
        if not compact.isdigit():
            raise ValidationError("Phone number must be a valid Australian mobile or landline number.")
        if re.fullmatch(r"4\d{8}", compact):
            raise ValidationError("Australian mobile numbers must start with 04. Did you mean to add a leading 0?")
        if not re.fullmatch(r"(04\d{8}|0[2378]\d{8})", compact):
            raise ValidationError(
                "Phone number must be a valid Australian mobile or landline number, "
                "for example 04XXXXXXXX or 03XXXXXXXX."
            )
        return compact

    @staticmethod
    def validate_phone(phone: str) -> None:
        """
        Validate that a phone number can be stored as an Australian domestic number.

        The phone parameter must be accepted by normalize_phone. ValidationError
        is raised when it cannot be stored as a domestic number.
        """
        AccountValidator.normalize_phone(phone)
