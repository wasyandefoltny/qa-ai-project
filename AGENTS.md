# AI-Native QA Repository

Стек: Python 3.11+, pytest, requests, Selenium (для майбутніх UI-тестів), Allure, Ruff. Локальний HTTP API не потребує зовнішніх сервісів чи токенів.

- qa_app/ — демонстраційний API та звітування.
- tests/api/ — API-тести; tests/ui/ та pages/ — UI і Page Objects.
- evidence/ — докази; .github/workflows/qa.yml — CI.
- .claude/ — правила, скіли, команди, агенти та хуки Claude.
- .agents/skills/ — QA-процеси Codex; .codex/agents/ — субагенти; .codex/hooks.json — хуки.
- Вкладені AGENTS.md визначають правила за шляхами.

## Команди з кореня
```shell
python -m pip install -r requirements.txt
python -m pytest -q
python -m ruff check .
python -m pytest --alluredir=allure-results --clean-alluredir
allure generate allure-results --clean -o allure-report
allure open allure-report
```
Windows: використовуй py -3.12 замість python та allure.cmd замість allure.
Не використовуй реальні секрети, production-сервіси, залежності між тестами, sleep для UI або необґрунтовані повтори. Не змінюй продукт чи assertions лише для проходження тесту. Не обходь guardrails. Перед завершенням запусти перевірки. Не вигадуй результатів тестів. Для gen-test застосовуй test-design, для analyze-fail — failure-triage, для UI-рев’ю — locator-review.

Викликай $gen-test, $review-qa, $analyze-fail у Codex. Перед завершенням виконай python scripts/codex_guard.py stop. qa-reviewer лише читає. Права субагентів успадковуються; для гарантованого read-only review використовуй окрему сесію codex --sandbox read-only.
