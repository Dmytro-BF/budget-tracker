# Project Portfolio: BudgetTrack

## Команда
| Учасник | Роль |
|---------|------|
| Саприка Дмитро Дмитрович | Project Lead / Analyst / Developer / Tester |

## Репозиторій
- GitHub: https://github.com/<ваш-логін>/budget-tracker
- CI Status: ![CI Badge](https://github.com/<ваш-логін>/budget-tracker/actions/workflows/ci.yml/badge.svg)

## Артефакти за лабораторними роботами
| ЛР | Тема | Документи/Артефакти | Посилання |
|----|------|---------------------|-----------|
| ЛР1 | Ідея та середовище | Бріф, Бачення, Специфікація v0.1, Команда | docs/ |
| ЛР2 | Вимоги (SRS) | SRS.docx, User_Stories.docx, Issues | docs/, docs/issues/ |
| ЛР3 | Планування (Agile) | project_plan.docx, Gantt | docs/, docs/diagrams/gantt.png |
| ЛР4 | BPMN | BPMN-діаграма | docs/diagrams/ |
| ЛР5 | Архітектура (UML) | Use Case, Class, Sequence | docs/diagrams/ |
| ЛР6 | Розробка (Git) | feature-гілка, squash merge, історія комітів | git log |
| ЛР7 | Метрики та рефакторинг | Звіт метрик, код до/після | src/budget_tracker/ |
| ЛР8 | Тестування | Тест-план, unit-тести | docs/test_plan.docx, tests/ |
| ЛР9 | CI/CD | GitHub Actions workflow, badge | .github/workflows/ci.yml |

## Ключові рішення проєкту
- Decimal замість float для грошових сум.
- Атомарний запис JSON-файлу (tempfile + os.replace).
- Валідація винесена в окремий модуль validation.py (SRP, CC ≤ 7).
- Storage як абстракція (DIP) – легко замінити на іншу СУБД.

## Використання ШІ у проєкті
- ЛР1-ЛР5: Claude – чернетки документів, діаграм (PlantUML-код), аналіз вимог.
- ЛР6: Claude – генерація коду та code review.
- ЛР7: Claude – аналіз метрик, пропозиції рефакторингу.
- ЛР8: Claude – генерація додаткових unit-тестів.
- ЛР9: Claude – чернетка CI workflow.
