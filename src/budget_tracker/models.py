"""Моделі даних BudgetTrack."""
from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from enum import Enum


class TransactionKind(str, Enum):
    INCOME = "income"
    EXPENSE = "expense"


@dataclass
class Transaction:
    id: int
    kind: TransactionKind
    amount: Decimal
    category: str
    day: date
    note: str = ""

    def signed_amount(self) -> Decimal:
        """Сума зі знаком: доходи додатні, витрати від'ємні."""
        return self.amount if self.kind == TransactionKind.INCOME else -self.amount
