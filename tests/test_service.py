from datetime import timedelta
from decimal import Decimal

import pytest

from budget_tracker.models import TransactionKind


def test_should_save_expense_when_data_is_valid(service, today):
    # Arrange
    amount = Decimal("250")
    # Act
    t = service.add_transaction(TransactionKind.EXPENSE, amount, "Їжа", today)
    # Assert
    assert t.id == 1 and t.amount == amount and service.balance() == Decimal("-250")


def test_should_increase_balance_when_income_is_added(service, today):
    service.add_transaction(TransactionKind.INCOME, 20000, "Зарплата", today)
    assert service.balance() == Decimal("20000")


def test_should_raise_value_error_when_category_is_blank(service, today):
    with pytest.raises(ValueError):
        service.add_transaction(TransactionKind.EXPENSE, 100, "  ", today)


def test_should_raise_value_error_when_day_is_in_future(service, today):
    with pytest.raises(ValueError):
        service.add_transaction(TransactionKind.EXPENSE, 100, "Їжа", today + timedelta(days=1))


def test_should_return_zero_when_no_transactions(service):
    assert service.balance() == Decimal("0")


def test_should_calculate_balance_when_income_and_expenses_exist(service, today):
    service.add_transaction(TransactionKind.INCOME, 20000, "Зарплата", today)
    service.add_transaction(TransactionKind.EXPENSE, 7500, "Оренда", today)
    assert service.balance(today, today) == Decimal("12500")


def test_should_assign_incremental_ids_when_several_transactions_added(service, today):
    first = service.add_transaction(TransactionKind.EXPENSE, 10, "Їжа", today)
    second = service.add_transaction(TransactionKind.EXPENSE, 20, "Їжа", today)
    assert (first.id, second.id) == (1, 2)
