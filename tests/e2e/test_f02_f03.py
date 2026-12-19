"""Three regression cases for the six-product SauceDemo demo catalog."""

import os
import re

import pytest
from playwright.sync_api import Page, expect


@pytest.fixture
def products(page: Page) -> Page:
    base_url = os.environ.get("SAUCE_BASE_URL", "https://www.saucedemo.com")
    page.goto(base_url.rstrip("/") + "/", wait_until="domcontentloaded")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(page.locator('[data-test="title"]')).to_have_text("Products")
    return page


@pytest.mark.parametrize(
    ("option", "expected_prices"),
    [
        pytest.param(
            "lohi",
            ["$7.99", "$9.99", "$15.99", "$15.99", "$29.99", "$49.99"],
            id="TC-F02-008",
        ),
        pytest.param(
            "hilo",
            ["$49.99", "$29.99", "$15.99", "$15.99", "$9.99", "$7.99"],
            id="TC-F02-009",
        ),
    ],
)
def test_product_prices_follow_selected_order(
    products: Page, option: str, expected_prices: list[str]
) -> None:
    sort = products.get_by_role("combobox", name="Sort products")
    sort.select_option(value=option)
    expect(sort).to_have_value(option)
    expect(
        products.locator('[data-test="inventory-item-price"]')
    ).to_have_text(expected_prices)


def test_TC_F03_001_open_bike_light_from_name(products: Page) -> None:
    name = "Sauce Labs Bike Light"
    title_link = products.locator('[data-test="item-0-title-link"]')
    card = products.locator('[data-test="inventory-item"]').filter(has=title_link)
    description = card.locator('[data-test="inventory-item-desc"]').inner_text()
    expect(title_link).to_have_text(name)
    expect(card.locator('[data-test="inventory-item-price"]')).to_have_text("$9.99")
    title_link.click()

    expect(products).to_have_url(re.compile(r"/inventory-item\.html\?id=0$"))
    expect(products.locator('[data-test="back-to-products"]')).to_be_visible()
    details = products.locator('[data-test="inventory-item"].inventory_details_container')
    expect(details).to_be_visible()
    expect(details.locator('[data-test="inventory-item-name"]')).to_have_text(name)
    expect(details.locator('[data-test="inventory-item-price"]')).to_have_text("$9.99")
    expect(details.locator('[data-test="inventory-item-desc"]')).to_have_text(description)
    image = details.get_by_role("img", name=name)
    expect(image).to_be_visible()
    expect(image).to_have_attribute("src", re.compile(r"bike-light-1200x1500"))
    image.evaluate("(img) => img.decode()")
