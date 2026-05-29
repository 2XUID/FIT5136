"""
Manage internal MSSRB student funds and transaction history.

Funds are an internal ledger only. This service updates student balances in CSV
storage and records transaction evidence, but it does not call external payment
gateways or handle bank/card details.
"""

from decimal import Decimal

from mssrb.entity.enums import TransactionType
from mssrb.entity.student import Student
from mssrb.entity.transaction import Transaction
from mssrb.repository.account_repository import AccountRepository
from mssrb.repository.transaction_repository import TransactionRepository
from mssrb.util.clock import Clock
from mssrb.util.exceptions import InsufficientFundsError, ValidationError
from mssrb.util.money import money
from mssrb.validator.money_validator import MoneyValidator


class FundsService:
    """
    Coordinate balance mutation and transaction persistence.

    Each non-zero debit, credit, or top-up writes the updated student account and
    then appends a transaction record for audit/history display.
    """

    def __init__(
        self,
        account_repository: AccountRepository,
        transaction_repository: TransactionRepository,
        clock: Clock,
    ) -> None:
        """
        Create a funds service with account and transaction repositories.

        account_repository stores balance changes, transaction_repository stores
        ledger history, and clock supplies transaction timestamps.
        """
        self.account_repository = account_repository
        self.transaction_repository = transaction_repository
        self.clock = clock

    def get_student(self, student_account_id: str) -> Student:
        """
        Return a student account or reject non-student account IDs.

        student_account_id is looked up in account storage. The matching Student
        is returned, or ValidationError is raised for missing/non-student IDs.
        """
        account = self.account_repository.find_by_id(student_account_id)
        if not isinstance(account, Student):
            raise ValidationError("Student account not found.")
        return account

    def top_up(self, student_account_id: str, amount: Decimal) -> Transaction:
        """
        Add internal funds to a student balance and record the top-up.

        The amount must be greater than AUD 0 and no more than AUD 1000 for one
        top-up, matching the current client baseline. student_account_id selects
        the student, and the created Transaction is returned.
        """
        amount = money(amount)
        MoneyValidator.validate_top_up(amount)
        student = self.get_student(student_account_id)
        student.balance = money(student.balance + amount)
        self.account_repository.save_account(student)
        return self.record_transaction(
            student,
            TransactionType.TOP_UP,
            amount,
            "",
            "Internal funds top-up",
        )

    def debit(
        self,
        student_account_id: str,
        amount: Decimal,
        transaction_type: TransactionType,
        reference_id: str,
        description: str,
    ) -> Transaction | None:
        """
        Deduct internal funds and record the debit transaction.

        Returns None for zero-value debits so package-only bookings and zero-cost
        adjustments do not create misleading money movements. reference_id and
        description are saved on the transaction row when a debit occurs.
        """
        amount = money(amount)
        if amount < Decimal("0.00"):
            raise ValidationError("Debit amount cannot be negative.")
        if amount == Decimal("0.00"):
            return None
        student = self.get_student(student_account_id)
        if student.balance < amount:
            raise InsufficientFundsError("Insufficient internal balance.")
        student.balance = money(student.balance - amount)
        self.account_repository.save_account(student)
        return self.record_transaction(student, transaction_type, -amount, reference_id, description)

    def credit(
        self,
        student_account_id: str,
        amount: Decimal,
        transaction_type: TransactionType,
        reference_id: str,
        description: str,
    ) -> Transaction | None:
        """
        Add internal funds back to a student balance and record the credit.

        Refund workflows use this method for room refunds and equipment-deposit
        refunds after cancellation, no-show, or check-out. reference_id and
        description are saved on the transaction row when a credit occurs.
        """
        amount = money(amount)
        if amount < Decimal("0.00"):
            raise ValidationError("Credit amount cannot be negative.")
        if amount == Decimal("0.00"):
            return None
        student = self.get_student(student_account_id)
        student.balance = money(student.balance + amount)
        self.account_repository.save_account(student)
        return self.record_transaction(student, transaction_type, amount, reference_id, description)

    def record_transaction(
        self,
        student: Student,
        transaction_type: TransactionType,
        amount: Decimal,
        reference_id: str,
        description: str,
    ) -> Transaction:
        """
        Append a transaction row for an already calculated balance state.

        Some events such as package-hour use or promo discount have AUD 0 ledger
        movement but still need visible audit history. The returned Transaction
        is the row appended to transaction history.
        """
        transaction = Transaction(
            transaction_id=TransactionRepository.new_transaction_id(),
            student_account_id=student.account_id,
            transaction_type=transaction_type,
            amount=money(amount),
            balance_after=money(student.balance),
            occurred_at=self.clock.now(),
            reference_id=reference_id,
            description=description,
        )
        self.transaction_repository.add_transaction(transaction)
        return transaction

    def list_transactions(self, student_account_id: str) -> list[Transaction]:
        """
        Return all transaction history for a student account.

        student_account_id is passed to the transaction repository, and the
        returned list contains that student's ledger rows.
        """
        return self.transaction_repository.list_for_student(student_account_id)
