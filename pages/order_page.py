from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.order_locators import OrderButton, OrderFormLocators
from locators.base_locators import BaseLocators

from pages.base_page import BasePage
from selenium.webdriver.common.keys import Keys

from urls import Urls
import allure


class OrderPage(BasePage):
   
    with allure.step("Заполняем поле имя"):
        def fill_name(self, name):
            self.type(OrderFormLocators.INPUT_NAME, name)

    with allure.step("Заполняем поле фамилия"):
        def fill_lastname(self, lastname):
            self.type(OrderFormLocators.INPUT_LASTNAME, lastname)   

    with allure.step("Заполняем поле адресс"):
        def fill_address(self, address):
            self.type(OrderFormLocators.INPUT_ADDRESS, address)

    with allure.step("Заполняем поле"):
        def fill_metro(self, station):
            self.click(OrderFormLocators.INPUT_METRO)
            
            self.click(OrderFormLocators.METRO_OPTION(station))

    with allure.step("Заполняем поле телефон"):        
        def fill_phone(self, phone):
            self.type(OrderFormLocators.INPUT_PHONE, phone)

    with allure.step("Кликаем на кнопку далее и ожидаем второй шаг"):        
        def click_next_button(self): #кликаем на кнопку далее и ожидаем второй шаг
            self.click(OrderButton.ORDER_BUTTON_NEXT)
        
            self.find(OrderFormLocators.INPUT_DATE)

    with allure.step("Заполняем поле дата"):  
        def fill_date(self, date):
            self.type(OrderFormLocators.INPUT_DATE, date + Keys.ESCAPE)
    
    with allure.step("Заполняем поле период аренды"):
        def select_rental_period(self, index): #кликаем на поле срок аренды и выбираем срок аренды
            self.click(OrderFormLocators.RENTAL_PERIOD)
            self.click(OrderFormLocators.RENTAL_OPTION_BY_INDEX(index))

    with allure.step("Клик по кнопке Заказать и ждем появления модального окна с кнопкой Да"):
        def click_order_button(self):
            self.click(OrderButton.ORDER_BUTTON_MIDDLE)
            self.find(OrderButton.ORDER_BUTTON_CONFIRM)

    with allure.step("Клик по кнопке Заказать"):    
        def confirm_order(self):
            self.click(OrderButton.ORDER_BUTTON_CONFIRM)

    with allure.step("Общий метод оформления заказа"):      
        def make_order(self, order_data):
            #Перевый шаг
            self.fill_name(order_data["name"])
            self.fill_lastname(order_data["lastname"])
            self.fill_address(order_data["address"])
            self.fill_metro(order_data["metro"])
            self.fill_phone(order_data["phone"])
            self.click_next_button()

            #Второй шаг
            self.fill_date(order_data["date"])
            self.select_rental_period(order_data["rental_index"])
            self.click_order_button()
            self.confirm_order()

    


