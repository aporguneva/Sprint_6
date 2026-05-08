import pytest
import allure


from pages.main_page import MainPage
from data import FAQData


class TestFAQ:

    @allure.title("Проверка ответов на вопросы на главной странице")
    @pytest.mark.parametrize("question_num, expected_text", [
        (1, FAQData.FIRST_ANSWER_TEXT),
        (2, FAQData.SECOND_ANSWER_TEXT),
        (3, FAQData.THIRD_ANSWER_TEXT),
        (4, FAQData.FOURTH_ANSWER_TEXT),
        (5, FAQData.FIFTH_ANSWER_TEXT),
        (6, FAQData.SIXTH_ANSWER_TEXT),
        (7, FAQData.SEVENTH_ANSWER_TEXT),
        (8, FAQData.EIGHTH_ANSWER_TEXT),
    ])
    def test_question_answer(self, driver, question_num, expected_text):
        faq = MainPage(driver)

        with allure.step("Принимаем куки"):
            faq.accept_cookies() 


        with allure.step("Скроллим к вопросам на главной странице"):
            faq.scroll_to_faq(question_num)

        with allure.step("Кликаем на вопрос"):
            faq.click_on_question(question_num)

        with allure.step("Проверяем, что ответ соответствует вопросу"):
            assert faq.is_answer_visible(question_num) and faq.get_answer_text(question_num) == expected_text