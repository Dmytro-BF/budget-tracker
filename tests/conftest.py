from datetime import date

import pytest

from budget_tracker.service import BudgetService
from budget_tracker.storage import JsonStorage


@pytest.fixture
def service(tmp_path):
    return BudgetService(JsonStorage(tmp_path / "data.json"))


@pytest.fixture
def today():
    return date.today()
