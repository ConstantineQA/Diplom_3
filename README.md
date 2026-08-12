# Task 3

### Основная информация о проекте
1. Автотесты написаны для учебного сервиса Stellar Burgers (https://qa-stellarburgers.education-services.ru/).
2. Основа для написания автотестов: pytest, selenium.
3. Команда для запуска: pytest -v

### Структура проекта

1. conftest.py - фикстуры
2. requirmements.txt - зависимости
3. WebdriverFactory.py - фабрика для кроссбраузерного тестирования
4. config.json - конфиг браузера для запуска тестов
5. endpoints.py - эндпоинты для api
6. data.py - данные для тестов
7. conftest.py - фикстуры
8. locators/ - директория с файлами локаторов по page
9. pages/ - директория с файлами page 
10. tests/test_constructor.py - тесты по созданию заказа, перехода в раздел Конструктор
11. tests/test_orders_feed.py - тесты Ленты Заказов
12. tests/test_password_recovery.py - тесты о восстановлении пароля
13. tests/test_personal_account - тесты профиля пользователя
14. allure-report/- отчеты о тестировании


### Перечень тестов
**test_constructor.py**
1. test_click_constructor_from_noauth - Проверка возможности перехода в раздел Конструктор из noAuth зоны
2. test_click_constructor_from_auth - Проверка возможности перехода в раздел Конструктор из Auth зоны
3. test_details_modal_ingredient - Проверка отображения всплывающего окна с деталями ингредиента
4. test_click_close_modal - Проверка закрытия модального окна с деталями ингредиента
5. test_counter_ingredient - Проверка увеличения каунтера ингредиента
6. test_create_order - Проверка возможности оформления заказа авторизованным пользователем

**test_orders_feed.py**
1. test_click_orders_feed_from_noauth - Проверка возможности перехода в раздел Лента Заказов из noAuth
2. test_click_orders_feed_from_auth - Проверка возможности перехода в раздел Лента Заказов из Auth
3. test_open_modal_details_order - Проверка отображения окна с деталями заказа
4. test_visible_order_in_history_and_feed - Проверка отображения заказа пользователя в истории и ленте заказов
5. test_counter_all_orders_feed - Проверка увеличения каунтера "Выполнено за все время"
6. test_counter_today_orders_feed - Проверка увеличения каунтера "Выполнено за сегодня"
7. test_visible_order_in_progress_box - Проверка отображения заказа в разделе "В работе"

**test_password_recovery.py**
1. test_click_recovery_password - Переход на страницу Восстановление пароля по клику на "Восстановить пароль"
2. test_open_reset_password_page - Проверка перехода на страницу восстановления пароля после ввода email по клику на "Восстановить"
3. test_active_condition_password_input - Проверка активности поля по клику на "показать/скрыть пароль"

**test_personal_account**
1. test_click_personal_account_noauth - Проверка возврата на страницу логина по клику на "личный кабнет" в шапке из noAuth зоны
2. test_click_personal_account_auth - Проверка перехода в раздел Личный кабнет по клику на "личный кабнет" в auth зоне
3. test_click_history_orders - Проверка перехода в раздел "История заказов"
4. test_logout - Проверка разлогина по нажатию на кнопку "Выход" в личном кабинете

### Запуск тестов
Перед запуском изменить в config.json браузер на необходимый (chrome или firefox)
```bash
1. Запуск тестов с сохранением результатов
pytest --alluredir=allure-results/firefox
pytest --alluredir=allure-results/chrome
```
```bash
2. Генерация html отчета
allure generate allure-results/firefox --clean -o allure-report-firefox
allure generate allure-results/chrome --clean -o allure-report-chrome
```
```bash
3. Проверка отчета локально
allure open allure-report-chrome
allure open allure-report-firefox
```
