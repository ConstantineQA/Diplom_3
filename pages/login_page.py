import locators.locators_login_page as locators
from pages.base_page import BasePage
import allure

class LoginPage(BasePage):

    #Страница
    URL = 'https://qa-stellarburgers.education-services.ru/login'
    
    #Методы
    @allure.step('Загрузка страницы')
    def load_recovery_password_page(self):
        self.wait_for_visible(locators.PASSWORD_RECOVERY)

    @allure.step('Клик на "восстановить пароль"')
    def click_recovery_password(self):
        self.click_element(locators.PASSWORD_RECOVERY)

    @allure.step('Ввод email')
    def enter_email(self, email):
        self.send_keys_to_element(locators.EMAIL_INPUT, email)

    @allure.step('Ввод пароля')
    def enter_password(self, password):
        self.send_keys_to_element(locators.PASSWORD_INPUT, password)
    
    @allure.step('Нажать на кнопку Войти')
    def click_login_button(self):
        self.click_element(locators.LOGIN_BUTTON)
