from pages.base_page import BasePage
from playwright.sync_api import Page


class CheckoutPage(BasePage):
    class Locators:
        FIRST_NAME_INPUT = "#first-name"
        LAST_NAME_INPUT = "#last-name"
        POSTAL_CODE = "#postal-code"
        CONTINUE_BUTTON = "#continue"
        FINISH_BUTTON = "#finish"
        ITEM_NAME = ".inventory_item_name"
        ITEM_DESCRIPTION = ".inventory_item_desc"
        CHECKOUT_CHECK_ICON = ".pony_express"
        CONFIRMATION_TITLE = ".complete-header"
        CONFIRMATION_TEXT = ".complete-text"
        ERROR_MESSAGE = ".error-message-container.error"
        INVENTORY_ITEM = '[data-test="inventory-item"]'

    def __init__(self, page: Page):
        super().__init__(page)
        self._first_name_input = page.locator(self.Locators.FIRST_NAME_INPUT)
        self._last_name_input = page.locator(self.Locators.LAST_NAME_INPUT)
        self._postal_code_input = page.locator(self.Locators.POSTAL_CODE)
        self._continue_button = page.locator(self.Locators.CONTINUE_BUTTON)
        self._item_name = page.locator(self.Locators.ITEM_NAME)
        self._item_description = page.locator(self.Locators.ITEM_DESCRIPTION)
        self._finish_button = page.locator(self.Locators.FINISH_BUTTON)
        self._checkout_check_icon = page.locator(self.Locators.CHECKOUT_CHECK_ICON)
        self._confirmation_title = page.locator(self.Locators.CONFIRMATION_TITLE)
        self._confirmation_text = page.locator(self.Locators.CONFIRMATION_TEXT)
        self._error_message = page.locator(self.Locators.ERROR_MESSAGE)
        self._inventory_item = page.locator(self.Locators.INVENTORY_ITEM)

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

    @property
    def item_name(self):
        return self._item_name

    @property
    def item_description(self):
        return self._item_description

    @property
    def finish_button(self):
        return self._finish_button

    @property
    def inventory_item(self):
        return self._inventory_item

    def click_continue_button(self):
        self.click_an_element(self._continue_button)

    def get_all_checkout_items(self):
        return self._inventory_item.all()

    def fill_checkout_form(self, first_name, last_name, postal_code):
        self._first_name_input.fill(first_name)
        self._last_name_input.fill(last_name)
        self._postal_code_input.fill(postal_code)
