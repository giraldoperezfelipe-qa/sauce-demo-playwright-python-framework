import random

from pages.base_page import BasePage
from playwright.sync_api import Page


class ProductPage(BasePage):
    class Locators:
        INVENTORY_ITEMS = ".inventory_item"
        ITEM_NAME = ".inventory_item_name"
        ITEM_DESCRIPTION = ".inventory_item_desc"
        CART_ICON = ".shopping_cart_link"
        CART_ITEMS_COUNTER = ".shopping_cart_badge"
        ADD_TO_CART_BUTTON = ".btn.btn_primary.btn_small.btn_inventory"
        FILTER = ".product_sort_container"
        PRICE_TAG = ".inventory_item_price"

    def __init__(self, page: Page):
        super().__init__(page)
        self._inventory_items = page.locator(self.Locators.INVENTORY_ITEMS)
        self._item_name = page.locator(self.Locators.ITEM_NAME)
        self._item_description = page.locator(self.Locators.ITEM_DESCRIPTION)
        self._cart_icon = page.locator(self.Locators.CART_ICON)
        self._add_to_cart_button = page.locator(self.Locators.ADD_TO_CART_BUTTON)
        self._filter = page.locator(self.Locators.FILTER)
        self._price_tag = page.locator(self.Locators.PRICE_TAG)
        self._cart_items_counter = page.locator(self.Locators.CART_ITEMS_COUNTER)

    @property
    def item_name(self):
        return self._item_name

    @property
    def item_description(self):
        return self._item_description

    @property
    def cart_items_counter(self):
        return self._cart_items_counter

    @property
    def cart_icon(self):
        return self._cart_icon

    def wait_for_first_inventory_item_to_be_visible(self):
        self.wait_for_element_to_be_visible(self._inventory_items.first)

    def click_cart_icon(self):
        self.click_an_element(self._cart_icon)

    def pick_random_n_products(self, number_of_products_to_add):
        self.wait_for_first_inventory_item_to_be_visible()
        all_items_in_list = self._inventory_items.all()
        number_of_products_in_list = len(all_items_in_list)

        if number_of_products_to_add <= 0:
            raise ValueError("Items to add to the cart can only be positive integers, please check")
        elif number_of_products_in_list < number_of_products_to_add:
            raise ValueError("You have requested to add more items to your cart than the currently amount available")
        else:
            # Select random unique items in list, based on the number_of_products
            return random.sample(all_items_in_list, number_of_products_to_add)

    def add_items_to_cart(self, items_to_add):
        for item in items_to_add:
            item.locator(self._add_to_cart_button).click()

    def extract_item_name(self, item):
        return self.extract_text_from_element(self._item_name)

    def extract_item_description(self, item):
        return self.extract_text_from_element(self._item_description)

    def get_items_price_list(self):
        all_items_prices_list = self._price_tag.all_inner_texts()
        return [float(price.replace('$', '')) for price in all_items_prices_list]

    def get_product_names_list(self):
        return self._item_name.all_inner_texts()

    def select_filter_option(self, option):
        self._filter.select_option(option)
