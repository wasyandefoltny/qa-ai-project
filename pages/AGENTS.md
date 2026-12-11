# UI / Selenium
- Використовуй Page Object Model: локатори та взаємодія в pages/, assertions у тестах.
- Пріоритет стабільним CSS (data-testid, унікальний id) або відносним XPath; не використовуй абсолютний XPath та індекси без потреби.
- Використовуй WebDriverWait та expected_conditions. time.sleep() заборонено.
- Фікстура драйвера повинна завершувати сесію через quit(); тест незалежний.
- На помилці додавай скріншот в Allure без персональних даних.

# Pytest, logging, Allure
- Назви test_<дія>_<очікування>; параметри мають читабельні ids.
- Використовуй @allure.step для повторюваних дій та with allure.step(...) для перевірок.
- logging: INFO для дій, WARNING для відхилень, ERROR для помилок; не логуй секрети.
- Фікстури мають прибирати ресурси через yield/finally. Не ковтай exceptions і не послаблюй assertions.
