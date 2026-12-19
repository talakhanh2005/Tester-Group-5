"""Two F06 regression scenarios mapped to TC-F06-001 and TC-F06-018."""
import os
import pytest
from playwright.sync_api import Page, expect

BASE = os.getenv("SAUCE_BASE_URL", "https://www.saucedemo.com").rstrip("/")

@pytest.fixture(autouse=True)
def sauce_test_ids(playwright):
    playwright.selectors.set_test_id_attribute("data-test")


def overview(page: Page, username: str, names: tuple[str, ...]):
    page.goto(BASE + "/")
    page.get_by_test_id("username").fill(username)
    page.get_by_test_id("password").fill("secret_sauce")
    page.get_by_test_id("login-button").click()
    expect(page).to_have_url(BASE + "/inventory.html")
    for name in names:
        page.get_by_test_id("inventory-item").filter(has_text=name).get_by_role(
            "button", name="Add to cart"
        ).click()
    if username == "problem_user":
        # F05 Last Name is broken for this demo account. Open F06 directly.
        page.goto(BASE + "/checkout-step-two.html")
        expect(page).to_have_url(BASE + "/checkout-step-two.html")
        return
    page.get_by_test_id("shopping-cart-link").click()
    page.get_by_test_id("checkout").click()
    page.get_by_test_id("firstName").fill("Khanh")
    page.get_by_test_id("lastName").fill("Test")
    page.get_by_test_id("postalCode").fill("700000")
    page.get_by_test_id("continue").click()
    expect(page).to_have_url(BASE + "/checkout-step-two.html")


def test_TC_F06_001_standard_order_summary(page: Page):
    overview(page, "standard_user", ("Sauce Labs Backpack",))
    expect(page.get_by_test_id("inventory-item-name")).to_have_text("Sauce Labs Backpack")
    expect(page.get_by_test_id("subtotal-label")).to_have_text("Item total: $29.99")
    expect(page.get_by_test_id("tax-label")).to_have_text("Tax: $2.40")
    expect(page.get_by_test_id("total-label")).to_have_text("Total: $32.39")


def test_TC_F06_018_problem_user_price_is_not_doubled(page: Page):
    overview(page, "problem_user", ("Sauce Labs Backpack",))
    expect(page.get_by_test_id("subtotal-label")).to_have_text("Item total: $29.99")
