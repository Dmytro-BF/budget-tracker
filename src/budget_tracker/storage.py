"""Збереження транзакцій у JSON-файлі."""
import json
import os
import tempfile
from abc import ABC, abstractmethod
from datetime import date
from decimal import Decimal
from pathlib import Path

from .models import Transaction, TransactionKind


class Storage(ABC):
    @abstractmethod
    def load(self):
        """Повертає список транзакцій."""

    @abstractmethod
    def save(self, items):
        """Зберігає список транзакцій."""


class JsonStorage(Storage):
    def __init__(self, path):
        self.path = Path(path)

    def load(self):
        if not self.path.exists():
            return []
        with self.path.open(encoding="utf-8") as f:
            raw = json.load(f)
        return [
            Transaction(r["id"], TransactionKind(r["kind"]), Decimal(r["amount"]),
                        r["category"], date.fromisoformat(r["day"]), r.get("note", ""))
            for r in raw
        ]

    def save(self, items):
        data = [
            {"id": t.id, "kind": t.kind.value, "amount": str(t.amount),
             "category": t.category, "day": t.day.isoformat(), "note": t.note}
            for t in items
        ]
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=str(self.path.parent), suffix=".tmp")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        os.replace(tmp, self.path)
