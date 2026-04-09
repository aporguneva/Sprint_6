import pytest
from selenium import webdriver
from data import Urls
from pages.base_page import BasePage

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Фикстура для инициализации и закрытия браузера
@pytest.fixture(scope = "function")
def driver():
    driver = webdriver.Firefox()
    driver.get(Urls.BASE_URL)

    BasePage(driver).accept_cookies()

    yield driver
    driver.quit()


