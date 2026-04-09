from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.base_locators import BaseLocators
from pages.base_page import BasePage
from data import Urls


class LogoPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        

# метод кликает по логотипу Яндекс
    def click_yandex_logo(self):
        self.wait.until(
            EC.element_to_be_clickable(BaseLocators.LOGO_YANDEX)).click()
    

# метод переключается на новую вкладку (последнюю открытую)
    def switch_to_new_tab(self):
        WebDriverWait(self.driver, 5).until(lambda d: len(d.window_handles) > 1)
        self.driver.switch_to.window(self.driver.window_handles[-1]) 

# комбинированный метод для клика на логотип Яндекс
    def click_yandex_logo_and_switch(self):
        self.click_yandex_logo()
        self.switch_to_new_tab()

# метод открывает страницу заказа   
    def open_order_page(self):
        self.driver.get(Urls.ORDER_URL)
        self.wait.until(EC.url_to_be(Urls.ORDER_URL))

# метод кликает по логотипу Самокат
    def click_scooter_logo(self):
        self.wait.until(
            EC.element_to_be_clickable(BaseLocators.LOGO_SCOOTER)).click()
    
# комбинированный метод для клика на логотип Самокат
    def open_order_page_and_click_scooter_logo(self):
        self.open_order_page()
        self.click_scooter_logo()
