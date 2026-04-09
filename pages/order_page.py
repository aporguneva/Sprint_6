from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.order_locators import OrderButton, OrderFormLocators
from pages.base_page import BasePage
from data import Urls, OrderData
from selenium.webdriver.common.keys import Keys


class OrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    # метод открывает страницу заказа   
    def open_order_page(self):
        self.driver.get(Urls.ORDER_URL)
        self.wait.until(EC.url_to_be(Urls.ORDER_URL))

    # Заполняем первый шаг формы заказа
    def fill_name(self, name):
        self.wait.until(EC.element_to_be_clickable(
            OrderFormLocators.INPUT_NAME)).send_keys(name)

    def fill_lastname(self, lastname):
        self.wait.until(EC.element_to_be_clickable(
            OrderFormLocators.INPUT_LASTNAME)).send_keys(lastname)

    def fill_address(self, address):
        self.wait.until(EC.element_to_be_clickable(
            OrderFormLocators.INPUT_ADDRESS)).send_keys(address)

    def fill_metro(self, station):
        self.wait.until(EC.element_to_be_clickable(OrderFormLocators.INPUT_METRO)).click()

        # выбор станции через lambda
        self.wait.until(
            EC.element_to_be_clickable(OrderFormLocators.METRO_OPTION(station))
        ).click()
        
    def fill_phone(self, phone):
        self.wait.until(EC.element_to_be_clickable(
            OrderFormLocators.INPUT_PHONE)).send_keys(phone)
        
    def click_next_button(self): #кликаем на кнопку далее и ожидаем второй шаг
        self.wait.until(EC.element_to_be_clickable(
            OrderButton.ORDER_BUTTON_NEXT)).click()
        
        self.wait.until(EC.visibility_of_element_located(
            OrderFormLocators.INPUT_DATE))

    # Заполняем второй шаг формы заказа
    def fill_date(self, date):
        self.wait.until(EC.element_to_be_clickable(
        OrderFormLocators.INPUT_DATE)).send_keys(date + Keys.ESCAPE)

    def select_rental_period(self, index): #кликаем на поле срок аренды и выбираем срок аренды
        self.wait.until(EC.element_to_be_clickable(
            OrderFormLocators.RENTAL_PERIOD)).click()
        self.wait.until(
            EC.element_to_be_clickable(
                OrderFormLocators.RENTAL_OPTION_BY_INDEX(index))
        ).click()

    def click_order_button(self):
        self.wait.until( EC.element_to_be_clickable(
            OrderButton.ORDER_BUTTON_MIDDLE) ).click()

    # ждем появления модального окна с кнопкой "Да"
        self.wait.until(EC.visibility_of_element_located(
            OrderButton.ORDER_BUTTON_CONFIRM))
        
    def confirm_order(self):
        self.wait.until(EC.element_to_be_clickable(
            OrderButton.ORDER_BUTTON_CONFIRM)).click()

    #общий метод оформления заказа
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

    


