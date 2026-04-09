from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.main_locators import FAQLocators
from locators.order_locators import OrderButton

from locators.base_locators import BaseLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    
    #Скролл к Вопросам о важном
    def scroll_to_faq(self, question_locator):
        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);", 
            WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(
                    question_locator)))

    #Клик на вопрос   
    def click_on_question(self, question_locator): #скроллим к "Вопросы о важном"
        self.driver.execute_script(
            "arguments[0].click();", WebDriverWait(
                self.driver, 5).until(
                    EC.element_to_be_clickable(question_locator)))
        

#Кнопки Заказать
    # Метод для клика по кнопке "Заказать"
    def click_order_button_top(self):
        self.wait.until(
            EC.element_to_be_clickable(
                OrderButton.ORDER_BUTTON_TOP)).click()
        
   

#Cкролл к кнопке Заказать и клик на нее
    def scroll_and_click_order_middle_button(self):
        order_button = self.wait.until(
            EC.presence_of_element_located(OrderButton.ORDER_BUTTON_MIDDLE)
        )
        # Скролл до элемента
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", order_button)
        # Клик после скролла
        self.wait.until(EC.element_to_be_clickable(OrderButton.ORDER_BUTTON_MIDDLE)).click()
            
   

            
        
   
    
        
    
        

    






    
   
        
        
   