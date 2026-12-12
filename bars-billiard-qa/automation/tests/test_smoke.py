from playwright.sync_api import Page, expect

def test_homepage_available(page: Page):
    response = page.goto("/", timeout= 5000)

    assert response is not None
    assert response.status == 200


def test_homepage_title(homepage: Page):
    expect(homepage).to_have_title("Бильярдный клуб БАРС — бильярд в Саратове · Первомайская, 74 и Астраханская, 40А")

def test_homeapge_head(homepage: Page):
    header_one = homepage.get_by_role("heading", level=1)
    expect(header_one).to_be_visible()
    expect(header_one).to_contain_text("БАРС")
    expect(header_one).to_contain_text("русский бильярд · американка · снукер")