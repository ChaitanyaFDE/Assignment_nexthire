"""A small Playwright smoke test for the public practice page."""

from playwright.sync_api import Page, expect


PRACTICE_PAGE_URL = "https://rahulshettyacademy.com/AutomationPractice/"


def test_practice_page_radio_and_dropdown_controls(page: Page) -> None:
    page.goto(PRACTICE_PAGE_URL, wait_until="domcontentloaded", timeout=30_000)

    expect(page).to_have_title("Practice Page")
    expect(page.get_by_role("heading", name="Practice Page")).to_be_visible()

    radio_buttons = page.locator('input[type="radio"]')
    assert radio_buttons.count() >= 2
    radio_buttons.nth(1).check()
    expect(radio_buttons.nth(1)).to_be_checked()

    dropdown = page.locator("select").first
    dropdown.select_option(label="Option2")
    expect(dropdown).to_have_value("option2")
