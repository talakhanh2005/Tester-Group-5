"""SauceDemo regression. Each pytest-playwright page has an isolated context."""
from playwright.sync_api import Page, expect

BASE = "https://www.saucedemo.com/"
LOCKED = "Epic sadface: Sorry, this user has been locked out."


def login(page: Page, user: str) -> None:
    page.goto(BASE, wait_until="domcontentloaded")
    page.get_by_placeholder("Username").fill(user)
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login", exact=True).click()


def test_f01_001_standard(page: Page) -> None:
    """TC-F01-001 / FR-F01-01"""
    login(page, "standard_user")
    expect(page).to_have_url(BASE + "inventory.html")
    expect(page.get_by_text("Products", exact=True)).to_be_visible()


def test_f01_002_locked(page: Page) -> None:
    """TC-F01-002 / FR-F01-02"""
    login(page, "locked_out_user")
    alert = page.get_by_role("alert")
    expect(alert).to_be_visible()
    expect(alert).to_have_text(LOCKED)
    expect(page).to_have_url(BASE)
    expect(page.get_by_role("button", name="Login", exact=True)).to_be_visible()
