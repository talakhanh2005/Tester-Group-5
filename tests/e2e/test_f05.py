"""F05 UI checks with expected failures for the two reported defects."""
import os
import re

import pytest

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
    page.locator('[data-test="continue"]').click()

    expect(page.get_by_role("alert")).to_contain_text("First Name is required")
    expect(page).to_have_url(re.compile(r"/checkout-step-one\.html$"))


def test_TC_F05_002_valid_information_opens_overview(page: Page) -> None:
    """A complete standard_user form proceeds to the order overview."""
    checkout_information(page, "standard_user")
    page.get_by_placeholder("First Name").fill("Tam")
    page.get_by_placeholder("Last Name").fill("Tester")
    page.get_by_placeholder("Zip/Postal Code").fill("700000")
    page.locator('[data-test="continue"]').click()

    expect(page).to_have_url(re.compile(r"/checkout-step-two\.html$"))
    expect(page.locator('[data-test="title"]')).to_have_text("Checkout: Overview")


@pytest.mark.xfail(strict=True, reason="TC-F05-015 reproduces the known problem_user field-mapping defect (issue #10)")
def test_TC_F05_015_problem_user_fields_remain_independent(page: Page) -> None:
    """First Name and Last Name should remain independent for problem_user.

    This is an expected failure while the upstream Last Name handler writes
    into First Name for problem_user.
    """
    checkout_information(page, "problem_user")
    page.get_by_placeholder("First Name").fill("Tam")
    page.get_by_placeholder("Last Name").fill("Tester")
    page.get_by_placeholder("Zip/Postal Code").fill("700000")
    expect(page.get_by_placeholder("First Name")).to_have_value("Tam")
    expect(page.get_by_placeholder("Last Name")).to_have_value("Tester")
    page.locator('[data-test="continue"]').click()

    expect(page).to_have_url(re.compile(r"/checkout-step-two\.html$"))


@pytest.mark.xfail(strict=True, reason="TC-F05-016 reproduces whitespace validation issue #22")
def test_TC_F05_016_first_name_whitespace_is_rejected(page: Page) -> None:
    """A whitespace-only required First Name should be rejected."""
    checkout_information(page, "standard_user")
    page.get_by_placeholder("First Name").fill(" ")
    page.get_by_placeholder("Last Name").fill("Tester")
    page.get_by_placeholder("Zip/Postal Code").fill("700000")
    page.locator('[data-test="continue"]').click()

    expect(page).to_have_url(re.compile(r"/checkout-step-one\.html$"))
    expect(page.get_by_role("alert")).to_contain_text("First Name is required")


@pytest.mark.xfail(strict=True, reason="UT-F05-005 reproduces the known error_user Last Name TypeError")
def test_UT_F05_005_error_user_can_enter_last_name(page: Page) -> None:
    """error_user should keep the Last Name value without a runtime error."""
    checkout_information(page, "error_user")
    last_name = page.get_by_placeholder("Last Name")
    last_name.fill("Tester")

    expect(last_name).to_have_value("Tester")
