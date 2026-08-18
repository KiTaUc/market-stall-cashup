# Market Stall Cashup

Сводит дневную кассу точки и считает расхождение между ожидаемой и фактической суммой.

## Запуск

```bash
python src/market_stall_cashup.py close --cash 1200 --card 800 --refunds 50 --expenses 100 --actual 1850
```

Проверка: `python -m unittest discover -s tests -v`. Инструмент работает локально и не отправляет записи во внешние сервисы.
