# Проєкт №3 — ШІ в тестуванні

AI-Native QA Repository: Python, pytest, requests, Allure, Ruff, Codex і Claude Code. Демонстраційний локальний API POST /orders приймає цілу quantity від 1 до 10 та повертає 201 і total = quantity × 5. Невалідні значення повертають 400.

## Запуск (Windows)
```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 -m pytest -q
py -3.12 -m ruff check .
py -3.12 scripts/demo_hooks.py
py -3.12 scripts/demo_codex_hooks.py
py -3.12 -m pytest tests --alluredir=allure-results --clean-alluredir
allure.cmd generate allure-results --clean -o allure-report
allure.cmd open allure-report
```
Allure CLI потребує Java. На Linux використовуй python та allure.

## Архітектура
- AGENTS.md / CLAUDE.md: контекст і правила.
- .claude/rules/ та вкладені AGENTS.md: UI/POM, API, pytest/logging/Allure.
- .agents/skills/ і .claude/skills/: test-design, failure-triage, locator-review.
- Codex: $gen-test, $review-qa, $analyze-fail; Claude: /gen-test, /review-qa, /analyze-fail.
- .codex/agents/ та .claude/agents/: qa-reviewer, test-writer.
- Три хуки: захист від секретів і небезпечних команд, статичний аналіз, верифікація pytest.
- CI: .github/workflows/qa.yml; Allure HTML та JSON зберігаються як artifact.
- tests/api/: 6 параметризованих сценаріїв; UI — правила та заготовки директорій, не виконані UI-тести.

## Демонстрація
На Windows 11 грудня 2026 року Codex виконав усі три робочі процеси, додав сценарій boolean-true, виконав Ruff і pytest. Allure показав 6 тестів, 100%. Деталі — [AI_WORKFLOW_DEMO.md](AI_WORKFLOW_DEMO.md). Конфігурація Claude не перевірялась у живій сесії через відсутність підписки. Перевірки guardrails не є повноцінним сканером секретів; права Codex-агентів обмежено інструкціями, не незалежною sandbox-політикою.

GitHub-копію відновлено з раніше підготовленої конфігурації і результатів локальної демонстрації; вона не претендує на побайтовий збіг із локальним комітом. Докази наведено текстом без оригінальних зображень.
