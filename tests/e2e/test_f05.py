"""Three F05 UI regressions mapped to the team's TC-F05 cases."""
import os
import re

from playwright.sync_api import Page, expect

BASE = os.getenv("SAUCE_BASE_URL", "https://www.saucedemo.com").rstrip("/")


def checkout_information(page: Page, username: str) -> None:
    page.goto(BASE + "/", wait_until="domcontentloaded")
    page.get_by_placeholder("Username").fill(username)
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    page.get_by_role("button", name=re.compile("Add to cart", re.IGNORECASE)).first.click()
    page.locator(".shopping_cart_link").click()
    page.get_by_role("button", name=re.compile("Checkout", re.IGNORECASE)).click()
    expect(page).to_have_url(re.compile(r"/checkout-step-one\.html$"))


def test_TC_F05_001_blank_required_fields(page: Page) -> None:
    """Blank fields keep the user on checkout and identify First Name."""
    checkout_information(page, "standard_user")
    page.get_by_test_id("continue").click()

    expect(page.get_by_role("alert")).to_contain_text("First Name is required")
    expect(page).to_have_url(re.compile(r"/checkout-step-one\.html$"))


def test_TC_F05_002_valid_information_opens_overview(page: Page) -> None:
    """A complete standard_user form proceeds to the order overview."""
    checkout_information(page, "standard_user")
    page.get_by_placeholder("First Name").fill("Tam")
    page.get_by_placeholder("Last Name").fill("Tester")
    page.get_by_placeholder("Zip/Postal Code").fill("700000")
    page.get_by_test_id("continue").click()

    expect(page).to_have_url(re.compile(r"/checkout-step-two\.html$"))
    expect(page.get_by_test_id("title")).to_have_text("Checkout: Overview")


def test_TC_F05_016_problem_user_valid_information_opens_overview(page: Page) -> None:
    """Valid fields for problem_user should remain separate and proceed.

    This is expected to fail while the upstream Last Name handler writes into
    First Name for problem_user. The assertion preserves the product defect.
    """
    checkout_information(page, "problem_user")
    page.get_by_placeholder("First Name").fill("Tam")
    page.get_by_placeholder("Last Name").fill("Tester")
    page.get_by_placeholder("Zip/Postal Code").fill("700000")
    expect(page.get_by_placeholder("First Name")).to_have_value("Tam")
    expect(page.get_by_placeholder("Last Name")).to_have_value("Tester")
    page.get_by_test_id("continue").click()

    expect(page).to_have_url(re.compile(r"/checkout-step-two\.html$"))
