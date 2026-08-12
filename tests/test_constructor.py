import allure
from pages.login_page import LoginPage
from pages.personal_account_page import PersonalAccountPage
from pages.constructor_page import ConstructorPage

class TestConstructor:

    @allure.title('Проверка возможности перехода в раздел Конструктор из noAuth зоны')
    @allure.description('Можно попасть в раздел из noAuth по клику на пункт "Конструктор" в шапке сайта')
    def test_click_constructor_from_noauth(self, driver):
        login_page = LoginPage(driver)
        constructor_page = ConstructorPage(driver)
        login_page.open_url(login_page.URL)
        login_page.load_recovery_password_page()
        constructor_page.click_constructor()
        constructor_page.load_constructor_page()
        assert constructor_page.get_current_url() == constructor_page.URL

    @allure.title('Проверка возможности перехода в раздел Конструктор из Auth зоны')
    @allure.description('Можно попасть в раздел из Auth по клику на пункт "Конструктор" в шапке сайта')
    def test_click_constructor_from_auth(self, driver, login_user):  
        constructor_page = ConstructorPage(driver)
        personal_account = PersonalAccountPage(driver)
        personal_account.click_personal_account() 
        personal_account.load_profile()   
        constructor_page.click_constructor()
        constructor_page.load_constructor_page()
        assert constructor_page.get_current_url() == constructor_page.URL

    @allure.title('Проверка отображения всплывающего окна с деталями ингредиента')
    @allure.description('По нажатию на ингредиент появляется окно с деталями')
    def test_details_modal_ingredient(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_url(constructor_page.URL)
        constructor_page.load_constructor_page()
        constructor_page.click_ingredient()
        constructor_page.load_modal_details()
        assert constructor_page.is_modal_displayed()

    @allure.title('Проверка закрытия модального окна с деталями ингредиента')
    @allure.description('Модальное окно закрывается по нажатию на крестик')
    def test_click_close_modal(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_url(constructor_page.URL)
        constructor_page.load_constructor_page()
        constructor_page.click_ingredient()
        constructor_page.load_modal_details()
        constructor_page.click_close_modal_details()
        assert constructor_page.is_modal_not_displayed()

    @allure.title('Проверка увеличения каунтера ингредиента')
    @allure.description('Каунтер увеличивается при лобавлении товара в заказ')
    def test_counter_ingredient(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_url(constructor_page.URL)
        constructor_page.load_constructor_page()  
        old_counter = constructor_page.get_ingredient_counter()
        constructor_page.drag_ingredient()
        new_counter = constructor_page.get_ingredient_counter()
        constructor_page.wait_for_ingredient_in_basket()
        #использую сравнение именно как >, а не new_counter = old_counter+1, булка добавляет сразу +2, а остальные ингредиенты по +1
        assert new_counter > old_counter

    @allure.title('Проверка возможности оформления заказа')
    @allure.description('Залогиненный пользователь может оформить заказ')
    def test_create_order(self, driver, login_user):
        constructor_page = ConstructorPage(driver)
        constructor_page.load_constructor_page()
        constructor_page.drag_ingredient()
        constructor_page.wait_for_ingredient_in_basket()
        constructor_page.click_create_order_button()
        constructor_page.load_modal_success_order()
        assert constructor_page.is_modal_success_displayed()
