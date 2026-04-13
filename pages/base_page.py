from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    with allure.step("Открываем страницу"):
        def open(self, url):
            self.driver.get(url)

    with allure.step("Кликаем на элемент"):
        def click(self, locator):
            self.wait.until(EC.element_to_be_clickable(locator)).click()

    with allure.step("Вводим текст"):
        def type(self, locator, text):
            self.wait.until(EC.element_to_be_clickable(locator)).send_keys(text)

    with allure.step("Находим элемент"):
        def find(self, locator):
            return self.wait.until(EC.visibility_of_element_located(locator))
    
    with allure.step("Ожидаем url"):
        def wait_url(self, url):
            return self.wait.until(EC.url_to_be(url))

    with allure.step("Ожидание, что URL содержит нужную часть"):
        def wait_url_contains(self, url):
            return self.wait.until(EC.url_contains(url))

    with allure.step("Ожидаем открытие нового окна"):
        def switch_to_new_tab(self):
            self.wait.until(lambda d: len(d.window_handles) > 1)
            self.driver.switch_to.window(self.driver.window_handles[-1])


    
    


    


    

    

    





