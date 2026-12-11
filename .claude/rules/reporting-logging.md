---
paths:
  - "tests/**/*.py"
  - "pages/**/*.py"
  - "qa_app/**/*.py"
---
# Pytest, logging, Allure
- Назви test_<дія>_<очікування>; параметри мають читабельні ids.
- Використовуй @allure.step для повторюваних дій та with allure.step(...) для перевірок.
- logging: INFO для дій, WARNING для відхилень, ERROR для помилок; не логуй секрети.
- Фікстури мають прибирати ресурси через yield/finally. Не ковтай exceptions і не послаблюй assertions.
