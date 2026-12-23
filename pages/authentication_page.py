from pages.base_page import BasePage
from playwright.sync_api import Page


class AuthenticationPage(BasePage):
    class Locators:
        USERNAME_PLACEHOLDER = "#user-name"
        PASSWORD_PLACEHOLDER = "#password"
        LOGIN_BUTTON = "#login-button"
        MENU_BUTTON = "#react-burger-menu-btn"
        LOGOUT_BUTTON = "#logout_sidebar_link"
        ERROR_MESSAGE = '[data-test="error"]'

    def __init__(self, page: Page):
        super().__init__(page)
        self._username_input = page.locator(self.Locators.USERNAME_PLACEHOLDER)
        self._password_input = page.locator(self.Locators.PASSWORD_PLACEHOLDER)
        self._login_button = page.locator(self.Locators.LOGIN_BUTTON)
        self._menu_button = page.locator(self.Locators.MENU_BUTTON)
        self._logout_button = page.locator(self.Locators.LOGOUT_BUTTON)
        self._error_message = page.locator(self.Locators.ERROR_MESSAGE)

    def navigate_to_login_page(self):
        self.page.goto("https://www.saucedemo.com/")

    def navigate_to_product_page(self):
        self.page.goto("https://www.saucedemo.com/inventory.html")

    def get_error_message_locator(self):
        return self._error_message

    def get_username_input_locator(self):
        return self._username_input

    def get_password_input_locator(self):
        return self._username_input

    def login(self, username, password):
        self.navigate_to_login_page()
        self._username_input.fill(username)
        self._password_input.fill(password)
        self._login_button.click()

    def logout(self):
        self._menu_button.click()
        self._logout_button.click()
