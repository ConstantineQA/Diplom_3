import locators.locators_reset_password_page as locators
from pages.base_page import BasePage
import allure

class ResetPasswordPage(BasePage):

    #Страница
    URL = 'https://qa-stellarburgers.education-services.ru/reset-password'

    #Методы
    @allure.step('Загрузка страницы')
    def load_reset_password_page(self):
        self.wait_for_visible(locators.SAVE_BUTTON)

    @allure.step('Клик на иконку "Показать пароль"')
    def click_see_password(self):
        self.click_element(locators.SEE_PASSWORD)

    @allure.step('Проверка что поле пароля активно')
    def is_password_input_active(self):
        return self.find_element(locators.ACTIVE_PASWWORD_INPUT) is not None

    @allure.step('Ожидание активности поля пароля')
    def password_input_active(self):
        self.wait_for_visible(locators.ACTIVE_PASWWORD_INPUT, timeout=5)
        return True
    