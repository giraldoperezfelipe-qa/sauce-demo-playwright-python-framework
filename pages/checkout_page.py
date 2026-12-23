from pages.base_page import BasePage
from playwright.sync_api import Page


class CheckoutPage(BasePage):
    class Locators:
        FIRST_NAME_INPUT = "#first-name"
        LAST_NAME_INPUT = "#last-name"
        POSTAL_CODE = "#postal-code"
        CONTINUE_BUTTON = "#continue"
        FINISH_BUTTON = "#finish"
        PRODUCT_NAME = ".inventory_item_name"
        PRODUCT_DESCRIPTION = ".inventory_item_desc"
        CHECKOUT_CHECK_ICON = ".pony_express"
        CONFIRMATION_TITLE = ".complete-header"
        CONFIRMATION_TEXT = ".complete-text"
        ERROR_MESSAGE = ".error-message-container.error"

    def __init__(self, page: Page):
        super().__init__(page)
        self._first_name_input = page.locator(self.Locators.FIRST_NAME_INPUT)
        self._last_name_input = page.locator(self.Locators.LAST_NAME_INPUT)
        self._postal_code_input = page.locator(self.Locators.POSTAL_CODE)
        self._continue_button = page.locator(self.Locators.CONTINUE_BUTTON)
        self._product_name = page.locator(self.Locators.PRODUCT_NAME)
        self._product_description = page.locator(self.Locators.PRODUCT_DESCRIPTION)
        self._finish_button = page.locator(self.Locators.FINISH_BUTTON)
        self._checkout_check_icon = page.locator(self.Locators.CHECKOUT_CHECK_ICON)
        self._confirmation_title = page.locator(self.Locators.CONFIRMATION_TITLE)
        self._confirmation_text = page.locator(self.Locators.CONFIRMATION_TEXT)
        self._error_message = page.locator(self.Locators.ERROR_MESSAGE)

    @property
    def checkout_check_icon(self):
        return self._checkout_check_icon

    @property
    def confirmation_title(self):
        return self._confirmation_title

    @property
    def confirmation_text(self):
        return self._confirmation_text

    @property
    def error_message(self):
        return self._error_message

    def get_product_name_text(self):
        return self._extract_text_from_element(self._product_name)

    def get_confirmation_title_text(self):
        return self._extract_text_from_element(self._confirmation_title)

    def get_confirmation_text(self):
        return self._extract_text_from_element(self._confirmation_text)

    def click_continue_button(self):
        self._click_an_element(self._continue_button)

    def click_finish_button(self):
        self._click_an_element(self._finish_button)

    def get_product_description_text(self):
        return self._extract_text_from_element(self._product_description)

    def fill_checkout_form(self, first_name, last_name, postal_code):
        self._first_name_input.fill(first_name)
        self._last_name_input.fill(last_name)
        self._postal_code_input.fill(postal_code)
