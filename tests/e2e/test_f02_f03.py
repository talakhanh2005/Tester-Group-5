"""Three regression cases for the six-product SauceDemo demo catalog."""

import os
import re

import pytest
from playwright.sync_api import Locator, Page, expect


class InventoryPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.sort_dropdown = page.get_by_role("combobox", name="Sort products")
        self.prices = page.locator('[data-test="inventory-item-price"]')

    def sort_by(self, option: str) -> None:
        self.sort_dropdown.select_option(value=option)

    def product_title(self, product_id: int) -> Locator:
        return self.page.locator(f'[data-test="item-{product_id}-title-link"]')

    def product_card(self, title: Locator) -> Locator:
        return self.page.locator('[data-test="inventory-item"]').filter(has=title)

    def open_product(self, title: Locator) -> "ProductDetailsPage":
        title.click()
        return ProductDetailsPage(self.page)


class ProductDetailsPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.back_button = page.locator('[data-test="back-to-products"]')
        self.container = page.locator(
            '[data-test="inventory-item"].inventory_details_container'
        )
        self.name = self.container.locator('[data-test="inventory-item-name"]')
        self.price = self.container.locator('[data-test="inventory-item-price"]')
        self.description = self.container.locator('[data-test="inventory-item-desc"]')

    def wait_for_product(self, product_id: int) -> None:
        expect(self.page).to_have_url(
            re.compile(rf"/inventory-item\.html\?id={product_id}$")
        )
        expect(self.back_button).to_be_visible()
        expect(self.container).to_be_visible()

    def product_image(self, name: str) -> Locator:
        return self.container.get_by_role("img", name=name)


@pytest.fixture
def products(page: Page) -> InventoryPage:
    base_url = os.environ.get("SAUCE_BASE_URL", "https://www.saucedemo.com")
    page.goto(base_url.rstrip("/") + "/", wait_until="domcontentloaded")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(page.locator('[data-test="title"]')).to_have_text("Products")
    return InventoryPage(page)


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
    products: InventoryPage, option: str, expected_prices: list[str]
) -> None:
    products.sort_by(option)
    expect(products.sort_dropdown).to_have_value(option)
    expect(products.prices).to_have_text(expected_prices)


def test_TC_F03_001_open_bike_light_from_name(products: InventoryPage) -> None:
    product_id = 0
    name = "Sauce Labs Bike Light"
    title = products.product_title(product_id)
    card = products.product_card(title)
    description = card.locator('[data-test="inventory-item-desc"]').inner_text()

    expect(title).to_have_text(name)
    expect(card.locator('[data-test="inventory-item-price"]')).to_have_text("$9.99")

    details = products.open_product(title)
    details.wait_for_product(product_id)
    expect(details.name).to_have_text(name)
    expect(details.price).to_have_text("$9.99")
    expect(details.description).to_have_text(description)

    image = details.product_image(name)
    expect(image).to_be_visible()
    expect(image).to_have_attribute("src", re.compile(r"bike-light-1200x1500"))
    image.evaluate("(img) => img.decode()")