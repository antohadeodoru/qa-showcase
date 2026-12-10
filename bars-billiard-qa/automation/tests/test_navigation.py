import pytest
from playwright.sync_api import Page, expect

@pytest.mark.parametrize("link, expected_url, header_name", [
    ('a[href="#howto"]', 'https://bars-billiard-saratov.ru/#howto', 'Правила на пальцах'),
    ('a[href="#promo"]', 'https://bars-billiard-saratov.ru/#promo', 'Акции и абонементы'),
    ('a[href="#clubs"]', 'https://bars-billiard-saratov.ru/#clubs', 'Два клуба'),
    ('a[href="#call"]', 'https://bars-billiard-saratov.ru/#call', 'Бронь по телефону'),
    ('a[href="#tournaments"]', 'https://bars-billiard-saratov.ru/#tournaments', 'Турниры'),
    ('a[href="#prices"]', "https://bars-billiard-saratov.ru/#prices", 'Цены'),
    ('a[href="#bar"]', 'https://bars-billiard-saratov.ru/#bar', 'Бар'),
    ('a[href="#contacts"]', 'https://bars-billiard-saratov.ru/#contacts', 'Контакты'),
    ('a[href="#rules"]', 'https://bars-billiard-saratov.ru/#rules', 'Вопросы')
])
def test_navigation_bar(page: Page, link, expected_url, header_name):
    page.goto("https://bars-billiard-saratov.ru/")
    navigation = page.locator("nav")
    section_link = navigation.locator(link)
    section_link.click()
    expect(page).to_have_url(expected_url)
    section_heading = page.get_by_role("heading", level=2, name=header_name)
    expect(section_heading).to_be_in_viewport()

def test_live_page(page: Page):
    page.goto("https://bars-billiard-saratov.ru/")
    navigation = page.locator("nav")
    page_link = navigation.locator('a[href="/live/"]')
    page_link.click()
    expect(page).to_have_url("https://bars-billiard-saratov.ru/live/")
    page_heading = page.get_by_role("heading", level=1, name="Трансляции турниров")
    expect(page_heading).to_be_in_viewport()