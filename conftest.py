import json
import pytest
import requests
from data import Data
from endpoints import Endpoints
from pages.login_page import LoginPage
from WebdriverFactory import WebdriverFactory
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from pages.constructor_page import ConstructorPage
import allure

@pytest.fixture(scope="function")
def driver():
    with open('config.json', 'r', encoding='utf-8') as file:
        config = json.load(file)
    browser_name = config['browser_name']
    driver = WebdriverFactory.getWebdriver(browser_name)
    driver.set_window_size(1920, 1080)
    driver.maximize_window()
    
    yield driver
    driver.quit()

#создание пользователя
@pytest.fixture
def create_user():
    user_data = {
        "email": Data.generate_random_email(),
        "password": Data.generate_random_string(),
        "name": Data.generate_random_string()
    }
    response = requests.post(f'{Endpoints.BASE_URL}{Endpoints.REGISTER}', data=user_data)
    result = {
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"],
        "accessToken": response.json()["accessToken"],
        "refreshToken": response.json()["refreshToken"],
        "response": response
    }   
    yield result   
    requests.delete(f'{Endpoints.BASE_URL}{Endpoints.USER}',headers={'Authorization': result['accessToken']})

#авторизация пользователя
@pytest.fixture
def login_user(driver, create_user):
    login_page = LoginPage(driver)
    login_page.open_url(login_page.URL)
    login_page.enter_email(create_user["email"])
    login_page.enter_password(create_user["password"])
    login_page.click_login_button()
    login_page.wait_url_update(ConstructorPage.URL)
    return create_user

#создание и атворизация пользователя с заказом
@pytest.fixture
def user_with_order(login_user):
    payload = {
        "ingredients": Data.VALID_INGREDIENTS
    }
    requests.post(f'{Endpoints.BASE_URL}{Endpoints.ORDERS_USER}',data=payload,headers={'Authorization': login_user['accessToken']})
    return login_user
