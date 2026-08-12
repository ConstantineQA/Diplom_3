import allure
from pages.login_page import LoginPage
from pages.personal_account_page import PersonalAccountPage
from pages.orders_feed_page import OrdersFeedPage
from pages.history_orders_page import HistoryOrdersPage
from pages.constructor_page import ConstructorPage

class TestOrdersFeed:

    @allure.title('Проверка возможности перехода в раздел Лента Заказов из noAuth')
    @allure.description('Можно попасть в раздел из noAuth по клику на пункт Лента Заказов в шапке сайта')
    def test_click_orders_feed_from_noauth(self, driver):
        login_page = LoginPage(driver)
        orders_feed_page = OrdersFeedPage(driver)
        login_page.open_url(login_page.URL)
        login_page.load_recovery_password_page()
        orders_feed_page.click_orders_feed()
        orders_feed_page.load_orders_feed_page()
        assert orders_feed_page.get_current_url() == orders_feed_page.URL

    @allure.title('Проверка возможности перехода в раздел Лента Заказов из Auth')
    @allure.description('Можно попасть в раздел из Auth по клику на пункт Лента Заказов в шапке сайта')
    def test_click_orders_feed_from_auth(self, driver, login_user):
        orders_feed_page = OrdersFeedPage(driver)
        personal_account = PersonalAccountPage(driver)
        personal_account.click_personal_account() 
        personal_account.load_profile() 
        orders_feed_page.click_orders_feed()
        orders_feed_page.load_orders_feed_page()
        assert orders_feed_page.get_current_url() == orders_feed_page.URL

    @allure.title('Проверка отображения окна с деталями заказа') 
    @allure.description('По клику на заказ в разделе Лента Заказов открывается окно с деталями заказа')
    def test_open_modal_details_order(self, driver, user_with_order):
        orders_feed_page = OrdersFeedPage(driver)
        orders_feed_page.click_orders_feed()
        orders_feed_page.load_orders_feed_page()
        orders_feed_page.click_first_order()
        orders_feed_page.load_modal_order_details()
        assert orders_feed_page.is_modal_order_displayed() 

    @allure.title('Проверка отображения заказа пользователя в истории и ленте заказов')
    @allure.description('заказ из истории заказов отображается в ленте')
    def test_visible_order_in_history_and_feed(self, driver, user_with_order):
        orders_feed_page = OrdersFeedPage(driver)
        personal_account = PersonalAccountPage(driver)
        history_orders = HistoryOrdersPage(driver)
        personal_account.click_personal_account() 
        personal_account.load_profile()
        personal_account.click_history_orders()
        history_orders.load_orders_history()
        order_in_history = history_orders.get_first_order_number()
        orders_feed_page.click_orders_feed()
        orders_feed_page.load_orders_feed_page()
        assert orders_feed_page.order_in_feed(order_in_history)

    @allure.title('Проверка увеличения каунтера "Выполнено за все время"')
    @allure.description('После создания заказа счетчик "Выполнено за все время" в ленте увеличивается')
    def test_counter_all_orders_feed(self, driver, login_user):
        orders_feed_page = OrdersFeedPage(driver)
        constructor_page = ConstructorPage(driver)
        orders_feed_page.click_orders_feed()
        orders_feed_page.load_orders_feed_page()
        old_counter = orders_feed_page.get_all_time_counter()

        constructor_page.click_constructor()
        constructor_page.load_constructor_page()
        constructor_page.drag_ingredient()
        constructor_page.wait_for_ingredient_in_basket()
        constructor_page.click_create_order_button()
        constructor_page.load_modal_success_order()

        constructor_page.click_close_modal_details()
        orders_feed_page.click_orders_feed()
        orders_feed_page.load_orders_feed_page()
        orders_feed_page.wait_for_all_time_counter_update(old_counter)
        new_counter = orders_feed_page.get_all_time_counter()
        #использую такой оператор сравнения, так как лента общая, одновременно со мной могли создаться еще заказы
        assert new_counter > old_counter


    @allure.title('Проверка увеличения каунтера "Выполнено за сегодня"')
    @allure.description('После создания заказа счетчик "Выполнено за сегодня" в ленте увеличивается')
    def test_counter_today_orders_feed(self, driver, login_user):
        orders_feed_page = OrdersFeedPage(driver)
        constructor_page = ConstructorPage(driver)
        orders_feed_page.click_orders_feed()
        orders_feed_page.load_orders_feed_page()
        old_counter = orders_feed_page.get_today_counter()

        constructor_page.click_constructor()
        constructor_page.load_constructor_page()
        constructor_page.drag_ingredient()
        constructor_page.wait_for_ingredient_in_basket()
        constructor_page.click_create_order_button()
        constructor_page.load_modal_success_order()
        constructor_page.click_close_modal_details()

        orders_feed_page.click_orders_feed()
        orders_feed_page.load_orders_feed_page()
        new_counter = orders_feed_page.get_today_counter()
        orders_feed_page.wait_today_counter_update(old_counter)
        #использую такой оператор сравнения, так как лента общая, одновременно со мной могли создаться еще заказы
        assert new_counter > old_counter


    @allure.title('Проверка отображения заказа в разделе "В работе"')
    @allure.description('После создания заказа, его номер отображается в разделе "В работе"')
    def test_visible_order_in_progress_box(self, driver, login_user):
        orders_feed_page = OrdersFeedPage(driver)
        constructor_page = ConstructorPage(driver)

        constructor_page.click_constructor()
        constructor_page.load_constructor_page()
        constructor_page.drag_ingredient()
        constructor_page.wait_for_ingredient_in_basket()
        constructor_page.click_create_order_button()
        constructor_page.load_modal_success_order()
        number_order = constructor_page.get_order_number_from_modal()
        constructor_page.click_close_modal_details()

        orders_feed_page.click_orders_feed()
        orders_feed_page.load_orders_feed_page()
    
        orders_feed_page.wait_for_order_in_progress(number_order)
        assert number_order in orders_feed_page.get_in_progress_orders()
        