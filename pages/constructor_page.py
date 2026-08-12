import locators.locators_constructor_page as locators
from pages.base_page import BasePage
import allure

class ConstructorPage(BasePage):

    URL = 'https://qa-stellarburgers.education-services.ru/'

    @allure.step('Клик на "конструктор" в шапке сайта')
    def click_constructor(self):
        self.click_element(locators.CONSTRUCTOR_LINK)

    @allure.step('Загрузка страницы конструктора')
    def load_constructor_page(self):
        self.wait_for_visible(locators.FIRST_INGREDIENT)

    @allure.step('Клик на ингредиент')
    def click_ingredient(self):
        self.click_element(locators.FIRST_INGREDIENT)

    @allure.step('Загрузка модального окна с деталями ингредиента')
    def load_modal_details(self):
        self.wait_for_visible(locators.MODAL_DETAILS_INGREDIENT)

    @allure.step('Проверка видимости модального окна')
    def is_modal_displayed(self):
        return self.is_element_displayed(locators.MODAL_DETAILS_INGREDIENT)

    @allure.step('Проверка что модальное окно закрыто')
    def is_modal_not_displayed(self):
        return self.is_element_not_present(locators.MODAL_DETAILS_INGREDIENT)

    @allure.step('Клик накрестик в модальном окне с деталями')
    def click_close_modal_details(self):
        self.click_element(locators.CLOSE_MODAL_BUTTON)

    @allure.step('Получить значение счётчика ингредиента')
    def get_ingredient_counter(self):
        return int(self.find_element(locators.COUNTER_FIRST_INGREDIENTS).text)

    @allure.step('Перетащить ингредиент в корзину')
    def drag_ingredient(self):
        self.drag_and_drop(locators.FIRST_INGREDIENT, locators.BURGER_BASKET)

    @allure.step('Увидеть ингредиент в корзине')
    def wait_for_ingredient_in_basket(self):
        self.wait_for_visible(locators.INGREDIENTS_IN_BASKET)

    @allure.step('Клик на кнопку Оформить заказ')
    def click_create_order_button(self):
        self.click_element(locators.CREATE_ORDER_BUTTON)

    @allure.step('Ожидание появления модального окна подтверждения заказа')
    def load_modal_success_order(self):  
        self.wait_for_visible(locators.SUCCESS_ORDER_MODAL)

    @allure.step('Проверка видимости модального окна успешного оформления заказа')
    def is_modal_success_displayed(self):
        return self.is_element_displayed(locators.SUCCESS_ORDER_MODAL)

    @allure.step('Получить номер заказа из окна подтверждения заказа')
    def get_order_number_from_modal(self):
        # Ждем, пока номер заказа не станет реальным, сменится с плейсхолдера 9999
        self.wait_for_text_change(locators.ORDER_NUMBER_IN_MODAL, '9999')
        element = self.find_element(locators.ORDER_NUMBER_IN_MODAL)
        order_number = element.text.strip()
        # Добавляем ведущий ноль из-за разницы отображения номера заказа в разделах
        order_number = '0' + order_number
        return order_number
    