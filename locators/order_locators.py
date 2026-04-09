from selenium.webdriver.common.by import By

#локаторы для заказа
class OrderButton:
    ORDER_BUTTON_TOP = (By.XPATH, "//button[@class='Button_Button__ra12g' and text()='Заказать']")
    ORDER_BUTTON_MIDDLE = (By.XPATH, "//button[contains(@class, 'Button_Button__ra12g') and contains(@class, 'Button_Middle__1CSJM') and text()='Заказать']")
    ORDER_BUTTON_NEXT= (By.XPATH, "//button[contains(@class, 'Button_Button__ra12g') and contains(@class, 'Button_Middle__1CSJM') and text()='Далее']")
    ORDER_BUTTON_CONFIRM = (By.XPATH, "//button[text()='Да']")

class OrderFormLocators:
    INPUT_NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    INPUT_LASTNAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    INPUT_ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    INPUT_METRO = (By.XPATH, "//input[@placeholder='* Станция метро']")

    INPUT_METRO = (By.XPATH, "//input[@placeholder='* Станция метро']") 
    METRO_ROKOSSOVSKOGO = (By.XPATH, "//div[text()='Бульвар Рокоссовского']") 
    METRO_CHERKIZOVSKAYA = (By.XPATH, "//div[text()='Черкизовская']") 
    METRO_OPTION = lambda station: (By.XPATH, f"//div[text()='{station}']")

    INPUT_PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    INPUT_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD = (By.XPATH, "//div[contains(@class, 'Dropdown-placeholder') and contains(text(), '* Срок аренды')]")
    RENTAL_OPTION_BY_INDEX = lambda index: (By.XPATH, f"(//div[@class='Dropdown-option'])[{index}]")
    
    ORDER_SUCCESS_MODAL = (By.XPATH, "//div[contains(text(),'Заказ оформлен')]")













