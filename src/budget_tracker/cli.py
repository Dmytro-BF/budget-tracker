"""Консольний інтерфейс BudgetTrack."""
import argparse
from datetime import date
from decimal import Decimal

from .models import TransactionKind
from .service import BudgetService
from .storage import JsonStorage


def build_parser():
    p = argparse.ArgumentParser(prog="budget", description="Облік особистого бюджету")
    p.add_argument("--data", default="data.json", help="файл даних")
    sub = p.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="додати транзакцію")
    add.add_argument("kind", choices=["income", "expense"])
    add.add_argument("amount")
    add.add_argument("category")
    add.add_argument("--date", default=None, help="РРРР-ММ-ДД (за замовчуванням сьогодні)")
    add.add_argument("--note", default="")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    service = BudgetService(JsonStorage(args.data))
    if args.command == "add":
        day = date.fromisoformat(args.date) if args.date else date.today()
        t = service.add_transaction(TransactionKind(args.kind), Decimal(args.amount), args.category, day, args.note)
        print(f"Збережено: #{t.id} {t.kind.value} {t.amount} {t.category} {t.day}")
    return 0
