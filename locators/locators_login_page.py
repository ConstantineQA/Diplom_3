from selenium.webdriver.common.by import By

#Локаторы
PASSWORD_RECOVERY = (By.XPATH, "//a[text()='Восстановить пароль']")
EMAIL_INPUT = (By.XPATH, "//div[contains(@class, 'input__container')][.//label[text()='Email']]//input")
PASSWORD_INPUT = (By.XPATH, "//input[@name ='Пароль']")
LOGIN_BUTTON = (By.XPATH, "//button[text() ='Войти']")
