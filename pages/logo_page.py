from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.base_locators import BaseLocators
from pages.base_page import BasePage
from urls import Urls
import allure



class LogoPage(BasePage):

    with allure.step("Клик по логотипу Яндекс"):
        def click_yandex_logo(self):
            self.click(BaseLocators.LOGO_YANDEX)
    

    with allure.step("Комбинированный метод для клика на логотип Яндекс"):
        def click_yandex_logo_and_switch(self):
            self.click_yandex_logo()
            self.switch_to_new_tab() 

    with allure.step("Открытие страницы оформления заказа"):
        def open_order_page(self):
            self.open(Urls.ORDER_URL)
            self.wait_url(Urls.ORDER_URL)

    with allure.step("Клик по логотипу Самокат"):
        def click_scooter_logo(self):
            self.click(BaseLocators.LOGO_SCOOTER)

    with allure.step("Комбинированный метод для клика на логотип Самокат"):
        def open_order_page_and_click_scooter_logo(self):
            self.open_order_page()
            self.click_scooter_logo()
