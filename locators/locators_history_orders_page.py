from selenium.webdriver.common.by import By

#Локаторы
ORDERS_LIST = (By.XPATH, "//ul[contains(@class, 'OrderHistory')]")
ORDER_NUMBER_IN_HISTORY = (By.XPATH, "//div[contains(@class, 'OrderHistory_textBox__')]//p[contains(@class, 'text_type_digits-default')][1]")