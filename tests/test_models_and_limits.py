from datetime import date
from decimal import Decimal

import pytest

from budget_tracker.models import Transaction, TransactionKind


def test_should_return_negative_amount_when_transaction_is_expense():
    t = Transaction(1, TransactionKind.EXPENSE, Decimal("100"), "Їжа", date(2026, 11, 20))
    assert t.signed_amount() == Decimal("-100")


def test_should_return_positive_amount_when_transaction_is_income():
    t = Transaction(1, TransactionKind.INCOME, Decimal("100"), "Зарплата", date(2026, 11, 20))
    assert t.signed_amount() == Decimal("100")


def test_should_warn_when_monthly_limit_is_exceeded(service, today):
    service.set_limit("Їжа", 1000)
    service.add_transaction(TransactionKind.EXPENSE, 1200, "Їжа", today)
    assert service.check_limit("Їжа", today) is True


def test_should_not_warn_when_spending_is_below_limit(service, today):
    service.set_limit("Їжа", 1000)
    service.add_transaction(TransactionKind.EXPENSE, 300, "Їжа", today)
    assert service.check_limit("Їжа", today) is False


def test_should_raise_value_error_when_limit_is_negative(service):
    with pytest.raises(ValueError):
        service.set_limit("Їжа", -5)


def test_should_build_report_with_shares_when_expenses_exist(service, today):
    service.add_transaction(TransactionKind.EXPENSE, 300, "Їжа", today)
    service.add_transaction(TransactionKind.EXPENSE, 100, "Транспорт", today)
    report = service.report_by_category()
    assert report["Їжа"] == (Decimal("300"), Decimal("75.0"))
