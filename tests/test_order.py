import pytest
import allure


from pages.main_page import MainPage
from pages.order_page import OrderPage

from locators.order_locators import *
from data import Urls, OrderData
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@allure.title("Проверка перехода к оформлению заказа по кнопке Заказать сверху")

def test_click_order_top_redirects_to_order_page(driver):
    main_page = MainPage(driver)
    
    with allure.step("Нажимаем кнопку Заказать сверху"):
        main_page.click_order_button_top()
    with allure.step("Проверяем переход на страницу заказа"):
        assert WebDriverWait(driver, 5).until(EC.url_to_be(Urls.ORDER_URL))

@allure.title("Проверка перехода к оформлению заказа по кнопке Заказать в середине страницы")
def test_scroll_and_click_order_middle_buttom(driver):
    main_page = MainPage(driver)

    with allure.step("Скроллим к кнопке в середине страницы и кликаем Заказать"):
        main_page.scroll_and_click_order_middle_button()
    
    with allure.step("Проверяем переход на страницу заказа"):
        assert WebDriverWait(driver, 5).until(EC.url_to_be(Urls.ORDER_URL))

@allure.title("Проверка оформления заказа")
@pytest.mark.parametrize("order_data", OrderData.ORDER_DATA)
def test_make_order_success(driver, order_data):
    page = OrderPage(driver)
    
    with allure.step("Открываем страницу заказа"):
        page.open_order_page()
    with allure.step("Создаём заказ"):
        page.make_order(order_data)

    with allure.step("Проверяем успешное оформление"):
        assert page.wait.until(EC.visibility_of_element_located(
            OrderFormLocators.ORDER_SUCCESS_MODAL))


    