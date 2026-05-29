"""
Persist internal transaction history in transactions.csv.

Transactions provide evidence for top-ups, booking payments, refunds, package
events, promo discounts, no-show forfeiture, and equipment deposit outcomes.
"""

from datetime import datetime
from decimal import Decimal
from pathlib import Path

from mssrb.entity.enums import TransactionType
from mssrb.entity.transaction import Transaction
from mssrb.repository.csv_repository import CsvRepository
from mssrb.util.csv_utils import safe_csv_text


class TransactionRepository:
    """
    Read and append transaction history records.

    Transactions are append-only from the application perspective so historical
    balance evidence is not overwritten.
    """

    FIELDNAMES = [
        "transaction_id",
        "student_account_id",
        "transaction_type",
        "amount",
        "balance_after",
        "occurred_at",
        "reference_id",
        "description",
    ]

    def __init__(self, data_dir: Path) -> None:
        """
        Create a transaction repository backed by transactions.csv.

        data_dir is the folder that contains the CSV data files. The repository
        stores a CsvRepository helper for transaction rows.
        """
        self.csv = CsvRepository(data_dir, "transactions.csv", self.FIELDNAMES)

    def list_transactions(self) -> list[Transaction]:
        """
        Return all transaction records.

        The returned list contains Transaction entities converted from every
        row in transactions.csv.
        """
        return [self._from_row(row) for row in self.csv.read_rows()]

    def list_for_student(self, student_account_id: str) -> list[Transaction]:
        """
        Return transactions for one student account.

        student_account_id is matched exactly against transaction rows. The
        returned list contains only that student's transaction history.
        """
        return [tx for tx in self.list_transactions() if tx.student_account_id == student_account_id]

    def add_transaction(self, transaction: Transaction) -> None:
        """
        Append one transaction row.

        transaction is converted to the fixed CSV schema and persisted to
        transactions.csv. Existing transaction rows are not replaced.
        """
        self.csv.append_row(self._to_row(transaction))

    @staticmethod
    def new_transaction_id() -> str:
        """
        Return a new transaction ID.

        The returned ID uses the transaction prefix for readability in CSV
        files.
        """
        return CsvRepository.new_id("tx")

    def _from_row(self, row: dict[str, str]) -> Transaction:
        """
        Convert one transactions.csv row into a Transaction entity.

        row must follow FIELDNAMES. Transaction type, Decimal amounts, and
        timestamp are parsed into domain types.
        """
        return Transaction(
            transaction_id=row["transaction_id"],
            student_account_id=row["student_account_id"],
            transaction_type=TransactionType(row["transaction_type"]),
            amount=Decimal(row["amount"]),
            balance_after=Decimal(row["balance_after"]),
            occurred_at=datetime.fromisoformat(row["occurred_at"]),
            reference_id=row["reference_id"],
            description=row["description"],
        )

    def _to_row(self, transaction: Transaction) -> dict[str, str]:
        """
        Convert a Transaction entity into the fixed CSV schema.

        transaction supplies the ledger data to serialize. Description text is
        escaped for CSV safety before the row dictionary is returned.
        """
        return {
            "transaction_id": transaction.transaction_id,
            "student_account_id": transaction.student_account_id,
            "transaction_type": transaction.transaction_type.value,
            "amount": str(transaction.amount),
            "balance_after": str(transaction.balance_after),
            "occurred_at": transaction.occurred_at.isoformat(timespec="seconds"),
            "reference_id": transaction.reference_id,
            "description": safe_csv_text(transaction.description),
        }
