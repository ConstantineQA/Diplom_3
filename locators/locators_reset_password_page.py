from selenium.webdriver.common.by import By

#Локаторы
SAVE_BUTTON = (By.XPATH, "//button[text()='Сохранить']")
SEE_PASSWORD = (By.XPATH , "//div[contains(@class,'icon-action')]")
ACTIVE_PASWWORD_INPUT = (By.XPATH, "//div[contains(@class, 'input_status_active')]//label[text()='Пароль']")
