import locators.locators_history_orders_page as locator
from pages.base_page import BasePage
import allure

class HistoryOrdersPage(BasePage):

    URL = 'https://qa-stellarburgers.education-services.ru/account/order-history'


    @allure.step('Загрузка страницы со списом заказов')
    def load_orders_history(self):
        self.wait_for_presence(locator.ORDERS_LIST)

    @allure.step('Получить номер первого заказа в истории')
    def get_first_order_number(self):
        return self.find_element(locator.ORDER_NUMBER_IN_HISTORY).text
    