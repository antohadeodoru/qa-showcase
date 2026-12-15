import pytest
from playwright.sync_api import Page, expect

@pytest.mark.parametrize("question_text", [
    ("Я совсем не умею играть. Это проблема?"),
    ("Сколько это стоит на компанию?"),
    ("Можно прийти со своей едой и напитками?"),
    ("Что есть, кроме бильярда?"),
    ("Как забронировать снукер?"),
    ("Если вы новичок"),
    ("Какая у нас атмосфера"),
    ("Как принято за бильярдным столом"),
])
def test_questions_shows(homepage: Page, question_text):
    questions_section = homepage.locator("#rules")
    question_item = questions_section.locator("details").filter(
        has=homepage.locator("summary").filter(has_text=question_text))
    question = question_item.locator("summary")
    answers = question_item.locator(":scope > :not(summary)")
    assert answers.count() > 0

    for answer in answers.all():
        expect(answer).to_be_hidden()
    
    question.click()
    
    for answer in answers.all():
        expect(answer).to_be_visible()
    question.click()
    for answer in answers.all():
        expect(answer).to_be_hidden()
