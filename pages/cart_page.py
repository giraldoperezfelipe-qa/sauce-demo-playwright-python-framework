from pages.base_page import BasePage
from playwright.sync_api import Page


class CartPage(BasePage):
    class Locators:
        TITLE = ".title"
        ITEM_NAME = ".inventory_item_name"
        ITEM_DESCRIPTION = ".inventory_item_desc"
        REMOVE_ITEM_BUTTON = ".btn.btn_secondary.btn_small.cart_button"
        CART_ITEM_CONTAINER = '.cart_item_label'
        CHECKOUT_BUTTON = "#checkout"
        CART_ITEM = '[data-test="inventory-item"]'

    def __init__(self, page: Page):
        super().__init__(page)
        self._title = page.locator(self.Locators.TITLE)
        self._item_name = page.locator(self.Locators.ITEM_NAME)
        self._item_description = page.locator(self.Locators.ITEM_DESCRIPTION)
        self._remove_item_button = page.locator(self.Locators.REMOVE_ITEM_BUTTON)
        self._checkout_button = page.locator(self.Locators.CHECKOUT_BUTTON)
        self._cart_item = page.locator(self.Locators.CART_ITEM)
        self._cart_item_container = page.locator(self.Locators.CART_ITEM_CONTAINER)

    @property
    def item_name(self):
        return self._item_name

    @property
    def item_description(self):
        return self._item_description

    @property
    def cart_item(self):
        return self._cart_item

    @property
    def cart_item_container(self):
        return self._cart_item_container

    def click_checkout_button(self):
        self._click_an_element(self._checkout_button)

    def get_cart_item_names(self):
        all_cart_items = self._cart_item.all()
        all_inner_texts = []

        for index in range(len(all_cart_items)):
            inner_text = all_cart_items[index].locator(self._item_name).inner_text()
            all_inner_texts.append(inner_text)

        return all_inner_texts

    def remove_items_by_name(self, target_names):
        for name in target_names:
            matching_item = self._cart_item.filter(has_text=name)
            matching_item.locator(self._remove_item_button).click()
