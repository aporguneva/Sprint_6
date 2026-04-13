import pytest
import allure


from pages.main_page import MainPage
from locators.main_locators import FAQLocators
from data import FAQData
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestFAQ:

    @allure.title("Проверка ответов на вопросы на главной странице")
    @pytest.mark.parametrize(
        "question_locator, answer_locator, expected_text",
        [
            (FAQLocators.FIRST_QUESTION, FAQLocators.FIRST_ANSWER, FAQData.FIRST_ANSWER_TEXT),
            (FAQLocators.SECOND_QUESTION, FAQLocators.SECOND_ANSWER, FAQData.SECOND_ANSWER_TEXT),
            (FAQLocators.THIRD_QUESTION, FAQLocators.THIRD_ANSWER, FAQData.THIRD_ANSWER_TEXT),
            (FAQLocators.FOURTH_QUESTION, FAQLocators.FOURTH_ANSWER, FAQData.FOURTH_ANSWER_TEXT),
            (FAQLocators.FIFTH_QUESTION, FAQLocators.FIFTH_ANSWER, FAQData.FIFTH_ANSWER_TEXT),
            (FAQLocators.SIXTH_QUESTION, FAQLocators.SIXTH_ANSWER, FAQData.SIXTH_ANSWER_TEXT),
            (FAQLocators.SEVENTH_QUESTION, FAQLocators.SEVENTH_ANSWER, FAQData.SEVENTH_ANSWER_TEXT), 
            (FAQLocators.EIGHTH_QUESTION, FAQLocators.EIGHTH_ANSWER, FAQData.EIGHTH_ANSWER_TEXT),
        ]
    )
    def test_question_answer(self, driver, question_locator, answer_locator, expected_text):
        faq = MainPage(driver)

        with allure.step("Принимаем куки"):
            faq.accept_cookies() 


        with allure.step("Скроллим к вопросам на главной странице"):
            faq.scroll_to_faq(question_locator)

        with allure.step("Кликаем на вопрос"):
            faq.click_on_question(question_locator)

        with allure.step("Проверяем, что ответ соответствует вопросу"):
            assert faq.get_answer_text(answer_locator) == expected_text