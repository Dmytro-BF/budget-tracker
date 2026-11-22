"""Перевірки вхідних даних транзакцій."""
from datetime import date
from decimal import Decimal

from .constants import MAX_AMOUNT, MAX_NOTE_LENGTH


def validate_kind(kind):
    if kind is None:
        raise ValueError("Тип операції не вказано")


def validate_amount(amount):
    """Повертає суму як Decimal або піднімає ValueError."""
    if amount is None:
        raise ValueError("Суму не вказано")
    value = Decimal(str(amount))
    if value <= 0:
        raise ValueError("Сума має бути додатною")
    if value > MAX_AMOUNT:
        raise ValueError("Сума перевищує допустиму")
    return value


def validate_category(category):
    """Повертає категорію без зайвих пробілів або піднімає ValueError."""
    if not isinstance(category, str) or not category.strip():
        raise ValueError("Категорія обов'язкова")
    return category.strip()


def validate_day(day):
    if day is None:
        raise ValueError("Дату не вказано")
    if day > date.today():
        raise ValueError("Дата в майбутньому")


def validate_note(note):
    if len(note) > MAX_NOTE_LENGTH:
        raise ValueError("Нотатка задовга")
