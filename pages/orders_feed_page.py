import locators.locators_orders_feed_page as locators
from pages.base_page import BasePage
import allure

class OrdersFeedPage(BasePage):

    URL = 'https://qa-stellarburgers.education-services.ru/feed'

    @allure.step('Клик на "Лента заказов" в шапке сайта')
    def click_orders_feed(self):
        self.click_element(locators.ORDERS_FEED_LINK)

    @allure.step('Загрузка страницы Лента Заказов')
    def load_orders_feed_page(self):
        self.wait_for_visible(locators.ORDERS_FEED_BOX)

    @allure.step('Клик на первый заказ из списка')
    def click_first_order(self):
        self.click_element(locators.FIRST_ORDER)

    @allure.step('Загрузка модального окна с  деталями заказа')
    def load_modal_order_details(self):
        self.wait_for_visible(locators.MODAL_DETAILS_ORDER)

    @allure.step('Увидеть модальное окно с деталями заказа') 
    def is_modal_order_displayed(self):
        return self.is_element_displayed(locators.MODAL_DETAILS_ORDER)

    @allure.step('Получить все номера заказов в ленте')
    def get_all_order_numbers(self):
        elements = self.driver.find_elements(*locators.ORDER_NUMBER_IN_FEED)
        numbers = []
        for el in elements:
            numbers.append(el.text)
        return numbers

    @allure.step('Проверка, что заказ есть в ленте')
    def order_in_feed(self, order_number):
        all_orders = self.get_all_order_numbers()
        return order_number in all_orders

    @allure.step('Получить значение счётчика "Выполнено за всё время"')
    def get_all_time_counter(self):
        return int(self.find_element(locators.ALL_TIME_COUNTER).text)

    @allure.step('Получить значение счётчика "Выполнено за сегодня"')
    def get_today_counter(self):
        return int(self.find_element(locators.TODAY_COUNTER).text)

    @allure.step('Ожидание обновления счетчика "Выполнено за все время"')
    def wait_for_all_time_counter_update(self, old_value):
        self.wait_for_counter_update(locators.ALL_TIME_COUNTER, old_value)

    @allure.step('Ожидание обновления счетчика "Выполнено за сегодня"')
    def wait_today_counter_update(self, old_value):
        self.wait_for_counter_update(locators.TODAY_COUNTER, old_value)


    @allure.step('Получить все заказы в разделе "В работе"')
    def get_in_progress_orders(self):
        elements = self.driver.find_elements(*locators.IN_PROGRESS_ORDERS)
        numbers = []
        for el in elements:
            text = el.text.strip()
            if text.isdigit():
                numbers.append(text)
        return numbers

    @allure.step('Дождаться появления номера заказа в разделе "В работе"')
    def wait_for_order_in_progress(self, order_number):
        self.wait_for_condition(lambda: order_number in self.get_in_progress_orders(), timeout=30)
