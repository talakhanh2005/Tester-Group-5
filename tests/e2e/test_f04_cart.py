"""F04 UI regression: TC-F04-006 and TC-F04-008; fresh browser context per test."""
import os
from playwright.sync_api import Page, expect

BASE = os.getenv("SAUCE_BASE_URL", "https://www.saucedemo.com").rstrip("/")

def dt(page: Page, key: str):
    return page.locator(f'[data-test="{key}"]')

def open_two_item_cart(page: Page):
    page.goto(BASE + "/")
    dt(page, "username").fill("standard_user")
    dt(page, "password").fill("secret_sauce")
    dt(page, "login-button").click()
    expect(page).to_have_url(BASE + "/inventory.html")
    dt(page, "add-to-cart-sauce-labs-backpack").click()
    dt(page, "add-to-cart-sauce-labs-bike-light").click()
    dt(page, "shopping-cart-link").click()
    expect(page).to_have_url(BASE + "/cart.html")

def test_TC_F04_006_two_distinct_items(page: Page):
    open_two_item_cart(page)
    expect(dt(page, "inventory-item")).to_have_count(2)
    expect(dt(page, "inventory-item-name")).to_have_text(["Sauce Labs Backpack", "Sauce Labs Bike Light"])
    expect(dt(page, "inventory-item-price")).to_have_text(["$29.99", "$9.99"])
    expect(dt(page, "item-quantity")).to_have_text(["1", "1"])
    expect(dt(page, "shopping-cart-badge")).to_have_text("2")

def test_TC_F04_008_remove_one_keep_other(page: Page):
    open_two_item_cart(page)
    dt(page, "remove-sauce-labs-bike-light").click()
    expect(dt(page, "inventory-item")).to_have_count(1)
    expect(dt(page, "inventory-item-name")).to_have_text("Sauce Labs Backpack")
    expect(dt(page, "inventory-item-price")).to_have_text("$29.99")
    expect(dt(page, "item-quantity")).to_have_text("1")
    expect(dt(page, "shopping-cart-badge")).to_have_text("1")
