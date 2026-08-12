from pages.login_page import LoginPage
from pages.personal_account_page import PersonalAccountPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.history_orders_page import HistoryOrdersPage
import allure

class TestPersonalAccount():


    @allure.title('Проверка возврата на страницу логина по клику на "личный кабнет" в шапке из noAuth зоны')
    @allure.description('Находясь в noAuth зоне клик на "личный кабнет" в шапке возвращает пользователя на страницу логина')
    def test_click_personal_account_noauth(self, driver):
        forgot_page = ForgotPasswordPage(driver)
        login_page = LoginPage(driver)
        personal_account = PersonalAccountPage(driver)
        forgot_page.open_url(forgot_page.URL)
        personal_account.click_personal_account()
        assert login_page.get_current_url() == LoginPage.URL


    @allure.title('Проверка перехода в раздел Личный кабнет по клику на "личный кабнет" в auth зоне')
    @allure.description('По клику на кнопку "личный кабнет" в шапке из авторизованной зоны происходит переход в раздел "Личный Кабнет" пользователя')
    def test_click_personal_account_auth(self, driver, login_user):
        personal_account = PersonalAccountPage(driver)
        personal_account.click_personal_account()
        personal_account.load_profile()       
        assert personal_account.get_current_url() == PersonalAccountPage.URL
        

    @allure.title('Проверка перехода в раздел "История заказов"')
    @allure.description('Проверка перехода в раздел "История заказов" по клику на одноименную кнопку в личном кабинете')
    def test_click_history_orders(self, driver, login_user):
        personal_account = PersonalAccountPage(driver)
        history_orders = HistoryOrdersPage(driver)
        personal_account.click_personal_account()
        personal_account.load_profile()
        personal_account.click_history_orders()
        history_orders.load_orders_history()
        assert history_orders.get_current_url() == HistoryOrdersPage.URL


    @allure.title('Проверка разлогина по нажатию на кнопку "Выход" в личном кабинете')
    @allure.description('По нажатию на кнопку "Выход" в личном кабинете пользователя происходит логаут')
    def test_logout(self, driver, login_user):
        personal_account = PersonalAccountPage(driver)
        login_page = LoginPage(driver)
        personal_account.click_personal_account()
        personal_account.load_profile()
        personal_account.click_logout_button()
        login_page.load_recovery_password_page()
        assert login_page.get_current_url() == LoginPage.URL
