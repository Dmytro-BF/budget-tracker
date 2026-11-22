"""Бізнес-логіка BudgetTrack."""
from datetime import date
from decimal import Decimal

from .models import Transaction, TransactionKind


class BudgetService:
    def __init__(self, storage):
        self.storage = storage
        self.transactions = storage.load()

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
