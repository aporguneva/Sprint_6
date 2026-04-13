from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.order_locators import OrderButton

from locators.base_locators import BaseLocators
from pages.base_page import BasePage
from selenium.common.exceptions import TimeoutException
import allure



class MainPage(BasePage):
    with allure.step("Метод принимает куки"):
        def accept_cookies(self):
            try:
                self.click(BaseLocators.COOKIE_CONFIRM_BUTTON)

            except TimeoutException:
                pass 

       
    with allure.step("Скролл к Вопросам о важном"):
        def scroll_to_faq(self, question_locator):
            self.driver.execute_script(
                "arguments[0].scrollIntoView(true);", 
                self.find(
                        question_locator))

    with allure.step("Клик на вопрос"):   
        def click_on_question(self, question_locator): 
            self.driver.execute_script(
                "arguments[0].click();", self.find(question_locator))

    with allure.step("Получаем текст ответа"):   
        def get_answer_text(self, answer_locator):
            return self.find(answer_locator).text
        

    with allure.step("Метод для клика по кнопке Заказать сверху"): 
        def click_order_button_top(self):
            self.click(OrderButton.ORDER_BUTTON_TOP)
        
   
    with allure.step("Cкролл к кнопке Заказать по середине страницы и клик на нее"): 
        def scroll_to_order_middle_button(self):
            order_button = self.find(OrderButton.ORDER_BUTTON_MIDDLE)                         
            # Скролл до элемента
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", order_button)

    with allure.step("Клик по кнопке Заказать по середине страницы"):     
        def click_order_button_middle(self):
            self.click(OrderButton.ORDER_BUTTON_MIDDLE)
            
   

            
        
   
    
        
    
        

    






    
   
        
        
   