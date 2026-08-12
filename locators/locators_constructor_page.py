from selenium.webdriver.common.by import By

CONSTRUCTOR_PAGE = (By.XPATH, "//h1[text()='Соберите бургер']")
CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']")
FIRST_INGREDIENT = (By.XPATH, "//a[contains(@class, 'BurgerIngredient')][1]")
MODAL_DETAILS_INGREDIENT = (By.XPATH, "//div[contains(@class, 'Modal_modal')]//h2[text()='Детали ингредиента']")
CLOSE_MODAL_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//button[contains(@class, 'close_modified')]")
COUNTER_FIRST_INGREDIENTS = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')]//p[contains(@class, 'counter_counter')])[1]")
BURGER_BASKET = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list')]")
INGREDIENTS_IN_BASKET = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list__')]//li[1]")
CREATE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
SUCCESS_ORDER_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal')]//p[text()='Дождитесь готовности на орбитальной станции']")
ORDER_NUMBER_IN_MODAL = (By.XPATH, "//h2[contains(@class, 'Modal_modal')]")
