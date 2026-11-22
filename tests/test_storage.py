from datetime import date
from decimal import Decimal

from budget_tracker.models import Transaction, TransactionKind
from budget_tracker.storage import JsonStorage


def test_should_return_empty_list_when_file_does_not_exist(tmp_path):
    assert JsonStorage(tmp_path / "missing.json").load() == []


def test_should_restore_transactions_when_saved_and_loaded(tmp_path):
    # Arrange
    storage = JsonStorage(tmp_path / "nested" / "data.json")
    items = [Transaction(1, TransactionKind.EXPENSE, Decimal("250.50"), "Їжа", date(2026, 11, 20), "обід"),
             Transaction(2, TransactionKind.INCOME, Decimal("20000"), "Зарплата", date(2026, 11, 1))]
    # Act
    storage.save(items)
    loaded = storage.load()
    # Assert
    assert loaded == items
