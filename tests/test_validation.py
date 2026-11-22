from datetime import date, timedelta
from decimal import Decimal

import pytest

from budget_tracker.validation import validate_amount, validate_category, validate_day, validate_note


class TestValidateAmount:
    def test_should_return_decimal_when_amount_is_valid(self):
        # Arrange
        amount = 250
        # Act
        result = validate_amount(amount)
        # Assert
        assert result == Decimal("250")

    def test_should_raise_value_error_when_amount_is_zero(self):
        # Arrange
        amount = 0
        # Act & Assert
        with pytest.raises(ValueError):
            validate_amount(amount)

    def test_should_raise_value_error_when_amount_exceeds_maximum(self):
        with pytest.raises(ValueError):
            validate_amount(Decimal("1000000.01"))

    def test_should_accept_maximum_amount_when_amount_equals_limit(self):
        assert validate_amount(1000000) == Decimal("1000000")

    def test_should_raise_value_error_when_amount_is_none(self):
        with pytest.raises(ValueError):
            validate_amount(None)


class TestValidateCategory:
    def test_should_strip_spaces_when_category_has_whitespace(self):
        assert validate_category("  Їжа ") == "Їжа"

    def test_should_raise_value_error_when_category_is_blank(self):
        with pytest.raises(ValueError):
            validate_category("   ")

    def test_should_raise_value_error_when_category_is_not_string(self):
        with pytest.raises(ValueError):
            validate_category(123)


class TestValidateDayAndNote:
    def test_should_raise_value_error_when_day_is_in_future(self):
        with pytest.raises(ValueError):
            validate_day(date.today() + timedelta(days=1))

    def test_should_raise_value_error_when_note_is_too_long(self):
        with pytest.raises(ValueError):
            validate_note("x" * 201)
