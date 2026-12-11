---
paths:
  - "tests/api/**/*.py"
  - "tests/conftest.py"
---
# API / requests
- Використовуй requests з timeout; перевіряй статус-код і зміст JSON.
- Параметризуй позитивні, негативні та граничні випадки.
- Ізолюй дані через function-scoped fixtures; не покладайся на порядок тестів.
- Токени лише зі змінних середовища, не з коду або логів.
- Для локального API використовуй fixture api_url; не звертайся до production.
