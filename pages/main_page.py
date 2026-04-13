from locators.main_locators import *
from pages.base_page import BasePage
from selenium.common.exceptions import TimeoutException
import allure



class MainPage(BasePage):
    @allure.step("Метод принимает куки")
    def accept_cookies(self):
        try:
            self.click(Cookie.COOKIE_CONFIRM_BUTTON)

        except TimeoutException:
            pass 

       
    @allure.step("Скролл к Вопросам о важном")
    def scroll_to_faq(self, question_num: int):
        locator = FAQLocators.QUESTIONS[question_num - 1]
        self.scroll_to(locator)

    @allure.step("Клик на вопрос")
    def click_on_question(self, question_num: int): 
        locator = FAQLocators.QUESTIONS[question_num - 1]
        self.js_click(locator)

    @allure.step("Получаем текст ответа")  
    def get_answer_text(self, question_num: int):
        locator = FAQLocators.ANSWERS[question_num - 1]
        return self.find(locator).text
        
    @allure.step("Проверить видимость ответа на вопрос {question_num}")
    def is_answer_visible(self, question_num: int):
        locator = FAQLocators.ANSWERS[question_num - 1]
        return self.find(locator)
        


   

            
        
   
    
        
    
        

    






    
   
        
        
   