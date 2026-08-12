from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import ElementClickInterceptedException
class BasePage:

    def __init__(self, driver):
        self.driver = driver

    #найти элемент
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    #клик на элемент. JS из-за того что в firefox обычный не работает
    def click_element(self, locator):
        try:
            WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(locator)).click()
        except ElementClickInterceptedException:
            element = self.driver.find_element(*locator)
            self.driver.execute_script("arguments[0].click();", element)

    #ожидание
    def wait_for_visible(self, locator, timeout=5):
        WebDriverWait(self.driver, timeout).until(expected_conditions.visibility_of_element_located(locator))

    def wait_for_presence(self, locator, timeout=5):
        WebDriverWait(self.driver, timeout).until(expected_conditions.presence_of_element_located(locator))
    
    #открыть ссылку
    def open_url(self, url):
        self.driver.get(url)

    #получить текущий URL 
    def get_current_url(self):
        return self.driver.current_url

    #ввод данных в поле
    def send_keys_to_element(self, locator, text):
        WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(locator)).send_keys(text)

    #проверка видимости элемента
    def is_element_displayed(self, locator):
        return self.find_element(locator).is_displayed()

    #проверка, что элемент не виден
    def is_element_not_present(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(expected_conditions.invisibility_of_element_located(locator))

    #drag and drop элемента. Через скрипт, потому что иные способы не сработали в firefox
    def drag_and_drop(self, source_locator, target_locator):
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)
    
        script = """
            const dataTransfer = new DataTransfer();
            const source = arguments[0];
            const target = arguments[1];
        
            source.dispatchEvent(new DragEvent('dragstart', { 
                dataTransfer: dataTransfer, 
                bubbles: true 
            }));
            target.dispatchEvent(new DragEvent('drop', { 
                dataTransfer: dataTransfer, 
                bubbles: true 
            }));
            source.dispatchEvent(new DragEvent('dragend', { 
                dataTransfer: dataTransfer, 
                bubbles: true 
            }));
        """
        self.driver.execute_script(script, source, target)

    #ожидание обновления счетчика
    def wait_for_counter_update(self, locator, old_value, timeout=5):
        WebDriverWait(self.driver, timeout).until(lambda driver: int(self.find_element(locator).text) > old_value)

    #ожидание обновления списка
    def wait_for_condition(self, condition, timeout=10):
        WebDriverWait(self.driver, timeout).until(lambda d: condition())

    #ожидание обновления урла
    def wait_url_update(self, url, timeout=10):
        WebDriverWait(self.driver, timeout).until(expected_conditions.url_to_be(url))

    #ожидание изменения текста элемента
    def wait_for_text_change(self, locator, old_text, timeout=10):
        WebDriverWait(self.driver, timeout).until(lambda d: self.find_element(locator).text != old_text)
