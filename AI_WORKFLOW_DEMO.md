# Proof of work — 11 грудня 2026

Джерело: результати локальної сесії Codex і скріншоти pytest/Allure, показані під час виконання проєкту. Нижче — текстовий опис, а не дослівний повний лог.

## 1. Review QA
```
$review-qa tests/api/test_orders.py
```
Codex залучив QA-reviewer. Знайдено прогалини: P2 — відсутня перевірка boolean true у quantity; P3 — порівняння JSON допускає рівність True == 1 та 1.0 == 1. Рекомендовано точну перевірку типу. Інші невкриті сценарії: 5, 1.0, "1", null, відсутнє поле, масив, невалідний JSON. Після рев’ю всі 5 вихідних тестів пройшли, Ruff і QA stop — OK; файли не редагувались.

## 2. Gen test
```
$gen-test Додай негативний API-тест для POST /orders, який перевіряє quantity=True та очікує статус 400.
```
Додано boolean-true до негативної параметризації.

| ID | Техніка | Дані | Крок | Очікування |
|---|---|---|---|---|
| min-valid | Нижня межа | 1 | POST /orders | 201, total=5 |
| max-valid | Верхня межа | 10 | POST /orders | 201, total=50 |
| below-min | Межа | 0 | POST /orders | 400 invalid_quantity |
| above-max | Межа | 11 | POST /orders | 400 invalid_quantity |
| wrong-type | Клас еквівалентності | "two" | POST /orders | 400 invalid_quantity |
| boolean-true | Клас еквівалентності | true | POST /orders | 400 invalid_quantity |

Таблиця рішень: якщо JSON невалідний — 400 invalid_json; якщо JSON валідний, quantity не є точним int або виходить за межі — 400 invalid_quantity; якщо точний int у межах — 201 і total. Не всі комбінації автоматизовано. У Codex після зміни: Ruff пройшов, pytest 6 passed, QA post і QA stop — OK.

## 3. Analyze fail
```
$analyze-fail Створи контрольоване падіння тимчасового автотесту, проаналізуй лог pytest, сформуй баг-репорт за шаблоном Jira. Після демонстрації видали тимчасовий тест і перевір, що всі 6 основних тестів проходять.
```
Тимчасовий тест навмисно очікував HTTP 201 для quantity=true. Pytest: assert 400 == 201, 1 failed, exit 1. Тимчасовий тест видалено, усі 6 основних пройшли.

| Поле Jira | Опис |
|---|---|
| Summary | Демонстраційний тест POST /orders помилково очікує 201 для quantity=true |
| Environment / Evidence | Windows, Python 3.12.1, pytest 9.2.0; assert 400 == 201 |
| Steps to Reproduce | Надіслати POST /orders з {"quantity": true}; перевірити status == 201 |
| Actual Result | HTTP 400, {"error": "invalid_quantity"}; assertion failed |
| Expected Result | За контрактом HTTP 400, invalid_quantity |
| Classification / Confidence | Test defect, висока впевненість; не дефект продукту |
| Severity | Low |
| Priority | Low |
| Recommendation | Використовувати правильний тест boolean-true |

## 4. Guardrails
Скрипти scripts/demo_hooks.py і scripts/demo_codex_hooks.py відтворюють блокування фіктивного секрету (exit 2), забороненого time.sleep у UI (exit 2), падіння тесту (exit 2), і пропуск коректних операцій (exit 0). На локальній демонстрації показано успішні Static quality guard: OK, Verification guard: OK. У живій сесії Codex зафіксовано QA post: OK та QA stop: OK. Окремий живий pre-hook block не зафіксовано; він перевіряється контрольованим скриптом.

## 5. Allure
Локальний фінальний звіт 11.12.2026 15:52:04: 6 test cases, 100%, 343 ms. Попередній звіт показував Allure steps, параметри, logging, setup/teardown. Для відтворення виконай команди README.

## 6. Обмеження
Результати локальної сесії не означають, що CI вже пройшов. Claude-конфігурація не запускалась у живій сесії. Роль reviewer фактично застосована; окремі технічні права Codex-агентів не доведені. MCP не додавався: вибрано субагенти та CI. GitHub-версія відновлена з підготовлених файлів, шостого сценарію і видимих результатів; локальні файли не були доступні побайтово.
