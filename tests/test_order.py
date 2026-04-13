import pytest
import allure


from pages.main_page import MainPage
from pages.order_page import OrderPage

from locators.order_locators import *
from data import OrderData
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from urls import Urls

class TestOrderNavigation:

    @allure.title("Проверка перехода к оформлению заказа по кнопке Заказать сверху")
    def test_click_order_top_redirects_to_order_page(self, driver):
        main_page = MainPage(driver)
        
        with allure.step("Нажимаем кнопку Заказать сверху"):
            main_page.click_order_button_top()
        with allure.step("Проверяем переход на страницу заказа"):
            assert main_page.wait_url(Urls.ORDER_URL)

    @allure.title("Проверка перехода к оформлению заказа по кнопке Заказать в середине страницы")
    def test_scroll_and_click_order_middle_buttom(self, driver):
        main_page = MainPage(driver)

        with allure.step("Скроллим к кнопке Заказать по середине страницы"):
            main_page.scroll_to_order_middle_button()
        with allure.step("Нажимаем кнопку Заказать по середине страницы"):
            main_page.click_order_button_middle()

        
        with allure.step("Проверяем переход на страницу заказа"):
            assert main_page.wait_url(Urls.ORDER_URL)


class TestOrderCreation1:

    @allure.title("Проверка оформления заказа по кнопке Заказать сверху")
    @pytest.mark.parametrize("order_data", OrderData.ORDER_DATA)
    def test_make_order_success_order_button_top(self, driver, order_data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        with allure.step("Нажимаем кнопку Заказать сверху"):
            main_page.click_order_button_top()
        with allure.step("Ожидаем переход на страницу заказа"):
            order_page.wait_url(Urls.ORDER_URL)

        
        with allure.step("Создаём заказ"):
            order_page.make_order(order_data)

        with allure.step("Проверяем успешное оформление"):
            assert order_page.find(
                OrderFormLocators.ORDER_SUCCESS_MODAL)
            

    @allure.title("Проверка оформления заказа по кнопке Заказать на середине страницы")
    @pytest.mark.parametrize("order_data", OrderData.ORDER_DATA)
    def test_make_order_success_order_button_middle(self, driver, order_data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        with allure.step("Скроллим к кнопке Заказать по середине страницы"):
            main_page.scroll_to_order_middle_button()
        with allure.step("Нажимаем кнопку Заказать по середине страницы"):
            main_page.click_order_button_middle()

        with allure.step("Ожидаем переход на страницу заказа"):
            order_page.wait_url(Urls.ORDER_URL)

        
        with allure.step("Создаём заказ"):
            order_page.make_order(order_data)

        with allure.step("Проверяем успешное оформление"):
            assert order_page.find(OrderFormLocators.ORDER_SUCCESS_MODAL).is_displayed()


    