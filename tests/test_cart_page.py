from helper.helpers import add_n_products_to_cart_and_retrieve_them
from playwright.sync_api import expect
from util.constants import Urls, AssertionErrors
from assertions.assertions import Assertions


class TestCartPage:
    @staticmethod
    def _check_items_in_cart_match_as_expected(product_page,
                                               cart_page,
                                               products_to_add):
        product_page.click_cart_icon()

        expect(cart_page.page,
               AssertionErrors.CartPage.CART_PAGE_URL_DOES_NOT_MATCH
               ).to_have_url(Urls.CART_URL)
        expect(cart_page.cart_item,
               AssertionErrors.CartPage.NUMBER_OF_PRODUCTS_IN_CART_DOES_NOT_MATCH
               ).to_have_count(products_to_add)

    def test_added_items_have_the_same_name_and_description_in_cart(self,
                                                                    product_page,
                                                                    cart_page,
                                                                    log_in_with_valid_credentials):
        products_to_add = 2

        # GIVEN: The user is logged in the product page
        log_in_with_valid_credentials()

        # WHEN: The user adds some elements from the list to the cart
        product_list = add_n_products_to_cart_and_retrieve_them(product_page, products_to_add, True)
        items_info_products_list = cart_page.get_each_item_info_from_list(product_list)

        # AND: The user checks the current cart
        self._check_items_in_cart_match_as_expected(product_page,
                                                    cart_page,
                                                    products_to_add)

        cart_list = cart_page.get_all_cart_items()
        items_info_cart_list = cart_page.get_each_item_info_from_list(cart_list)

        # THEN: The items in the cart must be the same items selected from the list
        assert items_info_products_list == items_info_cart_list, (
            f"{AssertionErrors.CartPage.ITEMS_IN_CART_ARE_NOT_THE_SAME_IN_PRODUCT_LIST}"
            f"\nExpected: {items_info_products_list!r}. \nGot: {items_info_cart_list!r}"
        )

    def test_remove_items_from_cart(self,
                                    product_page,
                                    cart_page,
                                    log_in_with_valid_credentials):
        products_to_add = 2

        # GIVEN: The user is logged in the product page
        log_in_with_valid_credentials()

        # AND: The user adds some elements from the list to the cart
        add_n_products_to_cart_and_retrieve_them(product_page, 2, False)

        # AND: The user checks the current cart
        self._check_items_in_cart_match_as_expected(product_page,
                                                    cart_page,
                                                    products_to_add)

        cart_list = cart_page.get_all_cart_items()
        items_info_cart_list = cart_page.get_each_item_info_from_list(cart_list)

        # WHEN: The user removes the element from the cart list
        cart_page.remove_items_by_item_info(items_info_cart_list)

        # THEN: The cart list is empty
        Assertions.expect_item_to_not_be_visible(cart_page.cart_item_container,
                                                 "Cart item container " + AssertionErrors.GeneralErrorMessages.IS_VISIBLE)
        Assertions.expect_item_to_not_be_visible(cart_page.item_name,
                                                 "Item name " + AssertionErrors.GeneralErrorMessages.IS_VISIBLE)
        Assertions.expect_item_to_not_be_visible(cart_page.item_description,
                                                 "Item description " + AssertionErrors.GeneralErrorMessages.IS_VISIBLE)
