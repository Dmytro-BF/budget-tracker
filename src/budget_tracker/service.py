"""Бізнес-логіка BudgetTrack."""
from decimal import Decimal

from .models import Transaction, TransactionKind
from .validation import validate_amount, validate_category, validate_day, validate_kind, validate_note


class SpendingLimit:
    def __init__(self, category, monthly_amount):
        self.category = category
        self.monthly_amount = monthly_amount



class BudgetService:
    def __init__(self, storage):
        self.storage = storage
        self.transactions = storage.load()
        self.limits = {}

    def _next_id(self):
        return max((t.id for t in self.transactions), default=0) + 1

    def add_transaction(self, kind, amount, category, day, note=""):
        validate_kind(kind)
        value = validate_amount(amount)
        name = validate_category(category)
        validate_day(day)
        validate_note(note)
        t = Transaction(self._next_id(), kind, value, name, day, note)
        self.transactions.append(t)
        self.storage.save(self.transactions)
        return t

    def balance(self, start=None, end=None):
        total = Decimal("0")
        for t in self.transactions:
            if start is not None and t.day < start:
                continue
            if end is not None and t.day > end:
                continue
            if t.kind == TransactionKind.INCOME:
                total += t.amount
            else:
                total -= t.amount
        return total

    def set_limit(self, category, amount):
        value = validate_amount(amount)
        name = validate_category(category)
        self.limits[name] = SpendingLimit(name, value)

    def check_limit(self, category, day):
        limit = self.limits.get(category)
        if limit is None:
            return False
        spent = Decimal("0")
        for t in self.transactions:
            if t.kind == TransactionKind.EXPENSE and t.category == category:
                if t.day.year == day.year and t.day.month == day.month:
                    spent += t.amount
        return spent > limit.monthly_amount

    def report_by_category(self, start=None, end=None):
        report = {}
        total = Decimal("0")
        for t in self.transactions:
            if t.kind != TransactionKind.EXPENSE:
                continue
            if start is not None and t.day < start:
                continue
            if end is not None and t.day > end:
                continue
            report[t.category] = report.get(t.category, Decimal("0")) + t.amount
            total += t.amount
        result = {}
        for category, amount in report.items():
            share = (amount / total * 100) if total > 0 else Decimal("0")
            result[category] = (amount, round(share, 1))
        return result
