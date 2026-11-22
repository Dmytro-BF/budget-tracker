"""Бізнес-логіка BudgetTrack."""
from datetime import date
from decimal import Decimal

from .models import Transaction, TransactionKind


class SpendingLimit:
    def __init__(self, category, monthly_amount):
        self.category = category
        self.monthly_amount = monthly_amount



class BudgetService:
    def __init__(self, storage):
        self.storage = storage
        self.transactions = storage.load()
        self.limits = {}

    def add_transaction(self, kind, amount, category, day, note=""):
        if kind is not None:
            if amount is not None:
                if amount > 0:
                    if amount <= 1000000:
                        if isinstance(category, str) and category.strip() != "":
                            if day is not None:
                                if day <= date.today():
                                    if len(note) <= 200:
                                        new_id = 1
                                        if len(self.transactions) > 0:
                                            new_id = max(t.id for t in self.transactions) + 1
                                        t = Transaction(new_id, kind, Decimal(str(amount)), category.strip(), day, note)
                                        self.transactions.append(t)
                                        self.storage.save(self.transactions)
                                        return t
                                    else:
                                        raise ValueError("Нотатка задовга")
                                else:
                                    raise ValueError("Дата в майбутньому")
                            else:
                                raise ValueError("Дату не вказано")
                        else:
                            raise ValueError("Категорія обов'язкова")
                    else:
                        raise ValueError("Сума перевищує допустиму")
                else:
                    raise ValueError("Сума має бути додатною")
            else:
                raise ValueError("Суму не вказано")
        else:
            raise ValueError("Тип операції не вказано")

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
        if amount is None or amount <= 0:
            raise ValueError("Сума має бути додатною")
        if amount > 1000000:
            raise ValueError("Сума перевищує допустиму")
        if category is None or category.strip() == "":
            raise ValueError("Категорія обов'язкова")
        self.limits[category.strip()] = SpendingLimit(category.strip(), Decimal(str(amount)))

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
