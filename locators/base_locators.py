from selenium.webdriver.common.by import By

class BaseLocators:
    LOGO_YANDEX = (By.XPATH, "//a[@href='//yandex.ru']")
    LOGO_SCOOTER = (By.XPATH, "//a[@href='/']")
    
    COOKIE_CONFIRM_BUTTON = (By.ID, "rcc-confirm-button")

