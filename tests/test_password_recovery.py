import allure
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage

class TestPasswordRecovery:

    allure.title('Переход на страницу Восстановление пароля по клику на "Восстановить пароль"')
    @allure.description('Страница восстановления пароля открывается в этой же вкладке')
    def test_click_recovery_password(self, driver):
        login_page = LoginPage(driver)
        forgot_page = ForgotPasswordPage(driver)
        login_page.open_url(LoginPage.URL)
        login_page.load_recovery_password_page()
        login_page.click_recovery_password()
        forgot_page.load_recovery_password_page()
        assert forgot_page.get_current_url() == ForgotPasswordPage.URL

    @allure.title('Проверка перехода на страницу восстановления пароля после ввода email по клику на "Восстановить"')
    @allure.description('После ввода email и нажатия на кнопку "Восстановить" в этой же вкладке открывается страница ввода пароля')
    def test_open_reset_password_page(self, driver):
        forgot_page = ForgotPasswordPage(driver)
        reset_page = ResetPasswordPage(driver)
        forgot_page.open_url(forgot_page.URL)
        forgot_page.load_recovery_password_page()
        forgot_page.enter_email()
        forgot_page.click_recovery_button()
        reset_page.load_reset_password_page()
        assert reset_page.get_current_url() == ResetPasswordPage.URL

    @allure.title('Проверка активности поля по клику на "показать/скрыть пароль"')
    @allure.description('По клику на кнопку "показать/скрыть пароль" поле становится активным')
    def test_active_condition_password_input(self, driver):
        forgot_page = ForgotPasswordPage(driver)
        reset_page = ResetPasswordPage(driver)
        forgot_page.open_url(forgot_page.URL)
        forgot_page.load_recovery_password_page()
        forgot_page.enter_email()
        forgot_page.click_recovery_button()
        reset_page.load_reset_password_page()
        reset_page.click_see_password()
        reset_page.password_input_active()
        assert reset_page.is_password_input_active()
