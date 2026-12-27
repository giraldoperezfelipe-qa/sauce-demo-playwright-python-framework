from pages.base_page import BasePage
from playwright.sync_api import Page


class CartPage(BasePage):
    class Locators:
        CHECKOUT_BUTTON = "#checkout"
        TITLE = ".title"
        ITEM_NAME = ".inventory_item_name"
        ITEM_DESCRIPTION = ".inventory_item_desc"
        REMOVE_ITEM_BUTTON = ".btn.btn_secondary.btn_small.cart_button"
        CART_ITEM_CONTAINER = '.cart_item_label'
        INVENTORY_ITEMS = ".inventory_item"
        INVENTORY_ITEM = '[data-test="inventory-item"]'

    def __init__(self, page: Page):
        super().__init__(page)
        self._title = page.locator(self.Locators.TITLE)
        self._item_name = page.locator(self.Locators.ITEM_NAME)
        self._item_description = page.locator(self.Locators.ITEM_DESCRIPTION)
        self._remove_item_button = page.locator(self.Locators.REMOVE_ITEM_BUTTON)
        self._checkout_button = page.locator(self.Locators.CHECKOUT_BUTTON)
        self._inventory_item = page.locator(self.Locators.INVENTORY_ITEM)
        self._cart_item_container = page.locator(self.Locators.CART_ITEM_CONTAINER)

    @property
    def item_name(self):
        return self._item_name

    @property
    def item_description(self):
        return self._item_description

    @property
    def inventory_item(self):
        return self._inventory_item

    @property
    def cart_item_container(self):
        return self._cart_item_container

    def click_checkout_button(self):
        self.click_an_element(self._checkout_button)

    def get_all_cart_items(self):
        return self._inventory_item.all()

    def remove_items_by_item_info(self, items_info):
        for (name, description) in items_info:
            matching_item = (
                self._inventory_item
                .filter(has=self.page.locator(self.Locators.ITEM_NAME, has_text=name))
                .filter(has=self.page.locator(self.Locators.ITEM_DESCRIPTION, has_text=description))
            )
            matching_item.locator(self._remove_item_button).click()
