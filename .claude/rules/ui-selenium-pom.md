---
paths:
  - "tests/ui/**/*.py"
  - "pages/**/*.py"
---
# UI / Selenium
- Використовуй Page Object Model: локатори та взаємодія в pages/, assertions у тестах.
- Пріоритет стабільним CSS (data-testid, унікальний id) або відносним XPath; не використовуй абсолютний XPath та індекси без потреби.
- Використовуй WebDriverWait та expected_conditions. time.sleep() заборонено.
- Фікстура драйвера повинна завершувати сесію через quit(); тест незалежний.
- На помилці додавай скріншот в Allure без персональних даних.
