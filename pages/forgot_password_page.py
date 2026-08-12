import locators.locators_forgot_password_page as locators
from pages.base_page import BasePage
from data import Data
import allure

class ForgotPasswordPage(BasePage):

    #Страница
    URL = 'https://qa-stellarburgers.education-services.ru/forgot-password'

    #Методы
    @allure.step('Загрузка страницы')
    def load_recovery_password_page(self):
        self.wait_for_visible(locators.RECOVERY_BURTTON)

    @allure.step('Ввод email')
    def enter_email(self):
        random_email = Data.generate_random_email()
        self.send_keys_to_element(locators.EMAIL_INPUT, random_email)

    @allure.step('Клик на кнопку "Восстановить"')
    def click_recovery_button(self):
        self.click_element(locators.RECOVERY_BURTTON)
        