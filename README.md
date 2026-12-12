# BudgetTrack

![CI](https://github.com/<ваш-логін>/budget-tracker/actions/workflows/ci.yml/badge.svg)

Застосунок для обліку особистого бюджету (доходи, витрати, ліміти, звіти).
Навчальний наскрізний проєкт з дисципліни «Інженерія програмного забезпечення».

## Використання

```
python -m budget_tracker add expense 250 Їжа --date 2026-11-20 --note "обід"
```

## Тестування

```
python -m pytest --cov=budget_tracker
```

## Architecture

- [BPMN: облік витрати з контролем ліміту](docs/diagrams/bpmn_expense.png)
- [UML Use Case](docs/diagrams/use_case.png)
- [UML Class](docs/diagrams/class.png)
- [UML Sequence: додавання витрати](docs/diagrams/sequence_add_expense.png)
