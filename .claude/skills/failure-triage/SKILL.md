---
name: failure-triage
description: Аналізує pytest traceback або Allure JSON і готує Jira bug report. Використовувати при падінні тестів.
---
# Failure Triage & Bug Report
**Активація:** падіння, traceback, analyze-fail.
**Вхід:** лог або Allure JSON, test node ID, контракт, середовище.
1. Знайди першу суттєву помилку, actual/expected, test ID та версії середовища.
2. Порівняй assertion з контрактом та реалізацією; перевір fixture, локатор і залежності.
3. За можливості відтвори один раз; не повторюй до випадкового проходження.
4. Класифікуй product defect / test defect / environment / insufficient evidence. Додай доказ та рівень впевненості.
5. Для проблем тесту або середовища запропонуй виправлення замість підтвердженого product bug.

**Jira template**
- Summary:
- Environment / Evidence:
- Steps to Reproduce:
- Actual Result:
- Expected Result:
- Classification / Confidence:
- Severity:
- Priority:
- Recommendation:
