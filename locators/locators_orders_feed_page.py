from selenium.webdriver.common.by import By

ORDERS_FEED_LINK = (By.XPATH, "//p[text()='Лента Заказов']")
ORDERS_FEED_BOX = (By.XPATH, "//div[contains(@class, 'OrderFeed_contentBox')]")
FIRST_ORDER = (By.XPATH, "//ul[contains(@class, 'OrderFeed_list__')]//li[contains(@class, 'OrderHistory_listItem__')][1]")
MODAL_DETAILS_ORDER = (By.XPATH, "//div[contains(@class, 'Modal_orderBox')]")
ORDER_NUMBER_IN_FEED = (By.XPATH, "//ul[contains(@class, 'OrderFeed_list')]//p[contains(@class, 'text_type_digits-default')]")
ALL_TIME_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
IN_PROGRESS_ORDERS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady__')]//li")
