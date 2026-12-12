import pytest
from playwright.sync_api import Page, expect

@pytest.mark.parametrize("link, expected_url, header_name", [
    ('a[href="#howto"]', '/#howto', 'Правила на пальцах'),
    ('a[href="#promo"]', '/#promo', 'Акции и абонементы'),
    ('a[href="#clubs"]', '/#clubs', 'Два клуба'),
    ('a[href="#call"]', '/#call', 'Бронь по телефону'),
    ('a[href="#tournaments"]', '/#tournaments', 'Турниры'),
    ('a[href="#prices"]', "/#prices", 'Цены'),
    ('a[href="#bar"]', '/#bar', 'Бар'),
    ('a[href="#contacts"]', '/#contacts', 'Контакты'),
    ('a[href="#rules"]', '/#rules', 'Вопросы')
])
def test_navigation_bar(homepage: Page, link, expected_url, header_name):
    navigation = homepage.locator("nav")
    section_link = navigation.locator(link)
    section_link.click()
    expect(homepage).to_have_url(expected_url)
    section_heading = homepage.get_by_role("heading", level=2, name=header_name)
    expect(section_heading).to_be_in_viewport()

def test_live_page(homepage: Page):
    navigation = homepage.locator("nav")
    page_link = navigation.locator('a[href="/live/"]')
    page_link.click()
    expect(homepage).to_have_url("/live/")
    page_heading = homepage.get_by_role("heading", level=1, name="Трансляции турниров")
    expect(page_heading).to_be_in_viewport()