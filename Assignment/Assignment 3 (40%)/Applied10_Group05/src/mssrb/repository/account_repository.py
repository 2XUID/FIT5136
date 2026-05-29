"""
Persist MSSRB account entities in accounts.csv.

The repository serialises Student and Admin records only. Role validation,
email uniqueness, password policy, and registration rules are handled by the
auth service and validators.
"""

from datetime import datetime
from decimal import Decimal
from pathlib import Path

from mssrb.entity.account import Account
from mssrb.entity.admin import Admin
from mssrb.entity.enums import Role
from mssrb.entity.student import Student
from mssrb.repository.csv_repository import CsvRepository
from mssrb.util.csv_utils import safe_csv_text


class AccountRepository:
    """
    Read, find, add, and update account CSV records.

    The repository converts rows into domain entities but does not decide which
    account operations are allowed.
    """

    FIELDNAMES = [
        "account_id",
        "role",
        "first_name",
        "last_name",
        "email",
        "password_hash",
        "student_id",
        "phone",
        "balance",
        "admin_id",
        "created_at",
    ]

    def __init__(self, data_dir: Path) -> None:
        """
        Create an account repository backed by accounts.csv.

        data_dir is the folder that contains the CSV data files. The repository
        stores a CsvRepository helper for account rows.
        """
        self.csv = CsvRepository(data_dir, "accounts.csv", self.FIELDNAMES)

    def list_accounts(self) -> list[Account]:
        """
        Return all student and admin accounts from CSV.

        The returned list contains Student or Admin entities converted from
        every row in accounts.csv.
        """
        return [self._from_row(row) for row in self.csv.read_rows()]

    def list_students(self) -> list[Student]:
        """
        Return only student accounts for student-ID lookups.

        The returned list filters list_accounts to Student entities.
        """
        return [account for account in self.list_accounts() if isinstance(account, Student)]

    def find_by_email(self, email: str) -> Account | None:
        """
        Find an account by case-insensitive email address.

        email is trimmed and compared in lowercase. The matching Account is
        returned, or None when no saved row matches.
        """
        wanted = email.strip().lower()
        for account in self.list_accounts():
            if account.email.lower() == wanted:
                return account
        return None

    def find_by_id(self, account_id: str) -> Account | None:
        """
        Find an account by persisted account ID.

        account_id is matched exactly against accounts.csv. The matching
        Account is returned, or None when it is not found.
        """
        for account in self.list_accounts():
            if account.account_id == account_id:
                return account
        return None

    def find_student_by_student_id(self, student_id: str) -> Student | None:
        """
        Find a student by Monash student ID.

        student_id is matched exactly against saved Student entities. The
        matching Student is returned, or None when it is not found.
        """
        for student in self.list_students():
            if student.student_id == student_id:
                return student
        return None

    def add_account(self, account: Account) -> None:
        """
        Append a new account row to accounts.csv.

        account is converted to the fixed account CSV schema and written to
        disk. This method does not check for duplicates.
        """
        self.csv.append_row(self._to_row(account))

    def save_account(self, account: Account) -> None:
        """
        Update an existing account row or append it if it is new.

        account is matched by account_id. The CSV file is rewritten with the
        updated row, or appended when no existing row has that ID.
        """
        rows = self.csv.read_rows()
        for index, row in enumerate(rows):
            if row["account_id"] == account.account_id:
                rows[index] = self._to_row(account)
                self.csv.write_rows(rows)
                return
        self.add_account(account)

    @staticmethod
    def new_account_id(role: Role) -> str:
        """
        Return a new account ID using the role name as prefix.

        role supplies the student or admin prefix used in the generated ID.
        """
        return CsvRepository.new_id(role.value.lower())

    def _from_row(self, row: dict[str, str]) -> Account:
        """
        Convert one accounts.csv row into a Student or Admin entity.

        row must follow FIELDNAMES and include a role value. The returned entity
        type depends on the saved role column.
        """
        role = Role(row["role"])
        created_at = datetime.fromisoformat(row["created_at"])
        if role == Role.STUDENT:
            return Student(
                account_id=row["account_id"],
                first_name=row["first_name"],
                last_name=row["last_name"],
                email=row["email"],
                password_hash=row["password_hash"],
                created_at=created_at,
                student_id=row["student_id"],
                phone=row["phone"],
                balance=Decimal(row["balance"]),
            )
        return Admin(
            account_id=row["account_id"],
            first_name=row["first_name"],
            last_name=row["last_name"],
            email=row["email"],
            password_hash=row["password_hash"],
            created_at=created_at,
            admin_id=row["admin_id"],
        )

    def _to_row(self, account: Account) -> dict[str, str]:
        """
        Convert a Student or Admin entity into the fixed CSV schema.

        account supplies the domain data to serialize. Free-text name fields are
        escaped for CSV safety before the row dictionary is returned.
        """
        student_id = ""
        phone = ""
        balance = ""
        admin_id = ""
        if isinstance(account, Student):
            student_id = account.student_id
            phone = account.phone
            balance = str(account.balance)
        elif isinstance(account, Admin):
            admin_id = account.admin_id
        return {
            "account_id": account.account_id,
            "role": account.role.value,
            "first_name": safe_csv_text(account.first_name),
            "last_name": safe_csv_text(account.last_name),
            "email": account.email,
            "password_hash": account.password_hash,
            "student_id": student_id,
            "phone": phone,
            "balance": balance,
            "admin_id": admin_id,
            "created_at": account.created_at.isoformat(timespec="seconds"),
        }
