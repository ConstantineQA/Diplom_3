from pages.base_page import BasePage
import locators.locators_personal_account_page as locators
import allure

class PersonalAccountPage(BasePage):

    #Страница
    URL = 'https://qa-stellarburgers.education-services.ru/account/profile'

    #Методы
    @allure.step('Клик на "личный кабнет" в шапке сайта')
    def click_personal_account(self):
        self.click_element(locators.PERSONAL_ACCOUNT)

    @allure.step('Загрузка страницы profile')
    def load_profile(self):
        self.wait_for_visible(locators.SAVE_BUTTON)

    @allure.step('Клик на ссылку История заказов')
    def click_history_orders(self):
        self.click_element(locators.HISTORY_ORDERS_LINK)

    @allure.step('Клик на кнопку выхода из аккаунта')
    def click_logout_button(self):
        self.click_element(locators.LOGOUT_BUTTON)
