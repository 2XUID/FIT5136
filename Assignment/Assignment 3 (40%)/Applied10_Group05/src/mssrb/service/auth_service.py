"""
Manage MSSRB authentication and account registration rules.

AuthService owns account-related business rules while repositories handle CSV
storage and the terminal boundary handles user input/output.
"""

from datetime import datetime

from mssrb.entity.account import Account
from mssrb.entity.admin import Admin
from mssrb.entity.enums import Role
from mssrb.entity.student import Student
from mssrb.repository.account_repository import AccountRepository
from mssrb.util.clock import Clock
from mssrb.util.constants import DEFAULT_STUDENT_BALANCE
from mssrb.util.exceptions import AuthenticationError, UnsupportedFeatureError, ValidationError
from mssrb.util.money import money
from mssrb.util.security import hash_password, password_needs_rehash, verify_password
from mssrb.validator.account_validator import AccountValidator


class AuthService:
    """
    Coordinate registration, login, profile update, and unsupported auth actions.

    The confirmed scope allows student self-registration, seeded/default admin
    creation, login, and student phone updates only.
    """

    def __init__(self, account_repository: AccountRepository, clock: Clock) -> None:
        """
        Create an auth service with account storage and a clock.

        account_repository persists student and admin accounts. clock supplies
        account creation times and keeps tests deterministic.
        """
        self.account_repository = account_repository
        self.clock = clock

    def register_student(
        self,
        first_name: str,
        last_name: str,
        student_id: str,
        email: str,
        password: str,
        phone: str,
    ) -> Student:
        """
        Register a new student account after validation and uniqueness checks.

        Student email and student ID must be unique, student email must use the
        Monash student domain, student ID must match the prototype 8-digit
        input rule, and password policy is validated before CSV write. The
        submitted name, email, password, student ID, and phone values are used
        to create and return a saved Student.
        """
        for value, label in [
            (first_name, "First name"),
            (last_name, "Last name"),
            (student_id, "Student ID"),
            (email, "Student email"),
            (password, "Password"),
            (phone, "Phone number"),
        ]:
            AccountValidator.validate_required(value, label)
        normalized_student_id = AccountValidator.normalize_student_id(student_id)
        AccountValidator.validate_student_email(email)
        AccountValidator.validate_password(password)
        normalized_phone = AccountValidator.normalize_phone(phone)
        if self.account_repository.find_by_email(email):
            raise ValidationError("Student email already exists.")
        if self.account_repository.find_student_by_student_id(normalized_student_id):
            raise ValidationError("Student ID already exists.")

        # Balance starts as internal MSSRB credit only; no external payment
        # provider is called during registration.
        student = Student(
            account_id=AccountRepository.new_account_id(Role.STUDENT),
            first_name=first_name.strip(),
            last_name=last_name.strip(),
            email=email.strip().lower(),
            password_hash=hash_password(password),
            created_at=self.clock.now(),
            student_id=normalized_student_id,
            phone=normalized_phone,
            balance=money(DEFAULT_STUDENT_BALANCE),
        )
        self.account_repository.add_account(student)
        return student

    def register_with_role(self, role: Role, *args, **kwargs) -> Student:
        """
        Allow only student self-registration through the public role path.

        role must be Role.STUDENT. Remaining arguments are passed to
        register_student, and the created Student is returned.
        """
        if role != Role.STUDENT:
            raise UnsupportedFeatureError("Only student self-registration is supported.")
        return self.register_student(*args, **kwargs)

    def create_default_admin(
        self,
        first_name: str,
        last_name: str,
        email: str,
        password: str,
        admin_id: str,
        created_at: datetime | None = None,
    ) -> Admin:
        """
        Create or return the default admin account used for demo data.

        Admin email must use the non-student Monash domain and cannot collide
        with a student account. Name, email, password, admin ID, and optional
        creation time are used to build the returned Admin.
        """
        AccountValidator.validate_admin_email(email)
        AccountValidator.validate_password(password)
        if self.account_repository.find_by_email(email):
            existing = self.account_repository.find_by_email(email)
            if isinstance(existing, Admin):
                return existing
            raise ValidationError("Default admin email conflicts with a student account.")
        admin = Admin(
            account_id=AccountRepository.new_account_id(Role.ADMIN),
            first_name=first_name.strip(),
            last_name=last_name.strip(),
            email=email.strip().lower(),
            password_hash=hash_password(password),
            created_at=created_at or self.clock.now(),
            admin_id=admin_id.strip(),
        )
        self.account_repository.add_account(admin)
        return admin

    def login(self, email: str, password: str) -> Account:
        """
        Authenticate an account by email and password hash.

        email is used to find the saved account and password is verified against
        the stored hash. The matching Account is returned, and legacy hashes may
        be upgraded after successful login.
        """
        account = self.account_repository.find_by_email(email)
        if account is None or not verify_password(password, account.password_hash):
            raise AuthenticationError("Invalid email or password.")
        if password_needs_rehash(account.password_hash):
            account.password_hash = hash_password(password)
            self.account_repository.save_account(account)
        return account

    def update_student_phone(self, student_account_id: str, new_phone: str) -> Student:
        """
        Update a student's phone number while keeping other profile fields read-only.

        student_account_id selects the student account, and new_phone is
        normalised before saving. The updated Student is returned.
        """
        normalized_phone = AccountValidator.normalize_phone(new_phone)
        account = self.account_repository.find_by_id(student_account_id)
        if not isinstance(account, Student):
            raise ValidationError("Only students can update student phone numbers.")
        account.update_phone(normalized_phone)
        self.account_repository.save_account(account)
        return account

    def change_password(self, *_args, **_kwargs) -> None:
        """Reject password change because it is outside the confirmed scope."""
        raise UnsupportedFeatureError("Password change is outside the confirmed MSSRB scope.")

    def reset_password(self, *_args, **_kwargs) -> None:
        """Reject password reset because it is outside the confirmed scope."""
        raise UnsupportedFeatureError("Password reset is outside the confirmed MSSRB scope.")
