from playwright.sync_api import Page
from pages.authentication_page import AuthenticationPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.product_page import ProductPage

from util.constants import CheckoutFormInfo

import re
from pathlib import Path
import allure
import pytest


def _safe_filename(name: str) -> str:
    return re.sub(r'[<>:"/\\|?*\[\]]', "_", name)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed and "page" in item.funcargs:
        page = item.funcargs["page"]
        screenshot_dir = Path("artifacts/screenshots")
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        path = screenshot_dir / f"{_safe_filename(item.name)}.png"

        try:
            if page.is_closed():
                return
            screenshot_bytes = page.screenshot(path=str(path), full_page=True)
            allure.attach(
                screenshot_bytes,
                name=path.name,
                attachment_type=allure.attachment_type.PNG,
            )
        except Exception as exc:
            # Never turn a screenshot failure into a pytest INTERNALERROR
            allure.attach(
                str(exc),
                name="screenshot_error",
                attachment_type=allure.attachment_type.TEXT,
            )


@pytest.fixture
def authentication_page(page: Page):
    return AuthenticationPage(page)


@pytest.fixture
def product_page(page: Page):
    return ProductPage(page)


@pytest.fixture
def cart_page(page: Page):
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page):
    return CheckoutPage(page)


@pytest.fixture
def log_in_with_valid_credentials(user_credentials, authentication_page):
    def _login():
        user, password = user_credentials["valid"]
        authentication_page.login(user, password)
    return _login


@pytest.fixture
def user_credentials():
    standard_user = "standard_user"
    secret_sauce = "secret_sauce"
    blank_string = ""

    return {
        "valid": (standard_user, secret_sauce),
        "invalid": ("qwerty123", "qwerty9685"),
        "blank_credentials": (blank_string, blank_string),
        "blank_username": (blank_string, secret_sauce),
        "blank_password": (standard_user, blank_string),
        "locked": ("locked_out_user", secret_sauce),
    }


@pytest.fixture
def checkout_form_states():
    blank_string = ""

    return {
        "every_entry_blank": (blank_string, blank_string, blank_string),
        "only_lastname": (blank_string, CheckoutFormInfo.LAST_NAME, blank_string),
        "only_name": (CheckoutFormInfo.FIRST_NAME, blank_string, blank_string),
        "name_and_lastname": (CheckoutFormInfo.FIRST_NAME, CheckoutFormInfo.LAST_NAME, blank_string)
    }
