from util.constants import AssertionErrors
from assertions.assertions import Assertions
from helper.helpers import (
    add_n_products_to_cart_and_retrieve_them,
    check_items_in_cart_match_as_expected
)


class TestCartPage:
    def test_added_items_have_the_same_name_and_description_in_cart(self,
                                                                    product_page,
                                                                    cart_page,
                                                                    log_in_with_valid_credentials):
        products_to_add = 2

        # GIVEN: The user is logged in the product page
        log_in_with_valid_credentials()

        # WHEN: The user adds some elements from the list to the cart
        product_list = add_n_products_to_cart_and_retrieve_them(product_page, products_to_add, True)
        items_info_products_list = \
            product_page.get_each_item_info_from_list(product_list,
                                                      product_page.Locators.ITEM_NAME,
                                                      product_page.Locators.ITEM_DESCRIPTION)

        # AND: The user checks the current cart
        product_page.click_cart_icon()
        check_items_in_cart_match_as_expected(cart_page,
                                              products_to_add)

        cart_list = cart_page.get_all_cart_items()
        items_info_cart_list = \
            cart_page.get_each_item_info_from_list(cart_list,
                                                   cart_page.Locators.ITEM_NAME,
                                                   cart_page.Locators.ITEM_DESCRIPTION)

        # THEN: The items in the cart must be the same items selected from the list
        assert items_info_products_list == items_info_cart_list, (
            f"{AssertionErrors.GeneralErrorMessages
            .ITEMS_IN_CONTAINER_ARE_NOT_THE_SAME_IN_EXPECTED_LIST.format(
                comparison="cart",
                expected="product"
            )}"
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
        product_page.click_cart_icon()
        check_items_in_cart_match_as_expected(cart_page,
                                              products_to_add)

        cart_list = cart_page.get_all_cart_items()
        items_info_cart_list = \
            cart_page.get_each_item_info_from_list(cart_list,
                                                   cart_page.Locators.ITEM_NAME,
                                                   cart_page.Locators.ITEM_DESCRIPTION)

        # WHEN: The user removes the element from the cart list
        cart_page.remove_items_by_item_info(items_info_cart_list)

        # THEN: The cart list is empty
        Assertions.expect_item_to_not_be_visible(cart_page.cart_item_container,
                                                 "Cart item container " + AssertionErrors.GeneralErrorMessages.IS_VISIBLE)
        Assertions.expect_item_to_not_be_visible(cart_page.item_name,
                                                 "Item name " + AssertionErrors.GeneralErrorMessages.IS_VISIBLE)
        Assertions.expect_item_to_not_be_visible(cart_page.item_description,
                                                 "Item description " + AssertionErrors.GeneralErrorMessages.IS_VISIBLE)
