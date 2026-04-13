import pytest
from pages.base_page import BasePage 
from pages.logo_page import LogoPage
import allure


from locators.base_locators import BaseLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from urls import Urls

class TestLogoNavigation:

    @allure.title("Проверка перехода к странице Яндекса по клику на логтип Яндекс")
    def test_check_yandex_logo(self, driver):
        logo = LogoPage(driver)

        with allure.step("Нажимаем логтип Яндекс"):
            logo.click_yandex_logo_and_switch()
        
        with allure.step("Проверяем, что перешли на страницу Яндекса"):
            assert logo.wait_url_contains(Urls.YANDEX_URL)



    @allure.title("Проверка перехода к главной странице сайта по клику на логтип Самокат")
    def test_click_scooter_logo_from_order_page_returns_to_main(self, driver):
        logo = LogoPage(driver)

        with allure.step("Открываем в начале страницу заказа а потом нажимаем логтип Самокат"):
            logo.open_order_page_and_click_scooter_logo()
        
        with allure.step("Проверяем, что перешли на главную страницу сайта"):
            assert logo.wait_url(Urls.BASE_URL)



    
   
        