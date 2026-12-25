from helper.helpers import add_n_products_to_cart_and_retrieve_them, extract_text_from_elements
from playwright.sync_api import expect
from util.constants import (Urls, AssertionErrors)
from assertions.assertions import Assertions


class TestCartPage:
    @staticmethod
    def _check_current_car_and_retrieve_item_names(product_page,
                                                   cart_page,
                                                   products_to_add):
        product_page.click_cart_icon()

        expect(cart_page.page,
               AssertionErrors.CartPage.CART_PAGE_URL_DOES_NOT_MATCH
               ).to_have_url(Urls.CART_URL)
        expect(cart_page.cart_item,
               AssertionErrors.CartPage.NUMBER_OF_PRODUCTS_IN_CART_DOES_NOT_MATCH
               ).to_have_count(products_to_add)
        return cart_page.get_cart_item_names()

    def test_added_items_have_the_same_name_in_cart(self,
                                                    authentication_page,
                                                    user_credentials,
                                                    product_page,
                                                    cart_page,
                                                    log_in_with_valid_credentials):
        products_to_add = 2

        # GIVEN: The user is logged in the product page
        log_in_with_valid_credentials()

        # WHEN: The user adds some elements from the list to the cart
        product_list = add_n_products_to_cart_and_retrieve_them(product_page, products_to_add, True)
        item_names_added_to_cart = extract_text_from_elements(product_list, product_page.item_name)

        # AND: The user checks the current cart
        item_names_in_cart = self._check_current_car_and_retrieve_item_names(product_page,
                                                                             cart_page,
                                                                             products_to_add)

        # THEN: The items in the cart must be the same items selected from the list
        assert sorted(item_names_added_to_cart) == sorted(item_names_in_cart), \
            AssertionErrors.CartPage.ITEMS_IN_CART_ARE_NOT_THE_SAME_IN_PRODUCT_LIST

    def test_remove_items_from_cart(self,
                                    authentication_page,
                                    user_credentials,
                                    product_page,
                                    cart_page,
                                    log_in_with_valid_credentials):
        products_to_add = 2

        # GIVEN: The user is logged in the product page
        log_in_with_valid_credentials()

        # AND: The user adds some elements from the list to the cart
        add_n_products_to_cart_and_retrieve_them(product_page, 2, False)

        # AND: The user checks the current cart
        item_names_in_cart = self._check_current_car_and_retrieve_item_names(product_page,
                                                                             cart_page,
                                                                             products_to_add)

        # WHEN: The user removes the element from the cart list
        cart_page.remove_items_by_name(item_names_in_cart)

        # THEN: The cart list is empty
        Assertions.expect_item_to_not_be_visible(cart_page.cart_item_container,
                                                 "Cart item container " + AssertionErrors.GeneralErrorMessages.IS_VISIBLE)
        Assertions.expect_item_to_not_be_visible(cart_page.item_name,
                                                 "Item name " + AssertionErrors.GeneralErrorMessages.IS_VISIBLE)
        Assertions.expect_item_to_not_be_visible(cart_page.item_description,
                                                 "Item description " + AssertionErrors.GeneralErrorMessages.IS_VISIBLE)
