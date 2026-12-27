import pytest

from assertions.assertions import Assertions
from helper.helpers import (
    login_and_add_n_products_to_cart,
    check_items_in_cart_match_as_expected
)
from util.constants import (
    AssertionErrors,
    CheckoutFormInfo,
    CheckoutMessages,
    CheckoutFormErrorMessages
)


class TestCheckoutPage:
    @staticmethod
    def _login_add_n_products_and_check_products_in_cart(product_page,
                                                         cart_page,
                                                         log_in_with_valid_credentials,
                                                         products_to_add):
        login_and_add_n_products_to_cart \
            (products_to_add, product_page, log_in_with_valid_credentials)

        product_page.click_cart_icon()
        check_items_in_cart_match_as_expected(cart_page,
                                              products_to_add)

    @staticmethod
    def _go_to_checkout_form_fill_it_and_go_to_next_step(cart_page,
                                                         checkout_page):
        cart_page.click_checkout_button()
        checkout_page.fill_checkout_form(CheckoutFormInfo.FIRST_NAME,
                                         CheckoutFormInfo.LAST_NAME,
                                         CheckoutFormInfo.ZIP_CODE)
        checkout_page.click_continue_button()

    def test_products_in_checkout_list_match_the_ones_in_cart_list(self,
                                                                   product_page,
                                                                   cart_page,
                                                                   checkout_page,
                                                                   log_in_with_valid_credentials):
        # GIVEN: The user is logged in, and adds elements from the list to the cart
        self._login_add_n_products_and_check_products_in_cart(product_page,
                                                              cart_page,
                                                              log_in_with_valid_credentials,
                                                              2)

        cart_list = cart_page.get_all_cart_items()
        items_info_cart_list = \
            cart_page.get_each_item_info_from_list(cart_list,
                                                   cart_page.Locators.ITEM_NAME,
                                                   cart_page.Locators.ITEM_DESCRIPTION)

        # WHEN: The user sends the checkout form
        self._go_to_checkout_form_fill_it_and_go_to_next_step(cart_page,
                                                              checkout_page)

        checkout_page.wait_for_element_to_be_visible(checkout_page.inventory_item.first)
        checkout_list = checkout_page.get_all_checkout_items()
        items_info_checkout_list = \
            checkout_page.get_each_item_info_from_list(checkout_list,
                                                       checkout_page.Locators.ITEM_NAME,
                                                       checkout_page.Locators.ITEM_DESCRIPTION)

        # THEN: The items in the checkout must be the same items in cart list
        assert items_info_cart_list == items_info_checkout_list, (
            f"{AssertionErrors.GeneralErrorMessages
            .ITEMS_IN_CONTAINER_ARE_NOT_THE_SAME_IN_EXPECTED_LIST.format(
                comparison="checkout",
                expected="cart"
            )}"
            f"\nExpected: {items_info_cart_list!r}. \nGot: {items_info_checkout_list!r}"
        )

    def test_send_checkout_form_and_finish_process(self,
                                                   product_page,
                                                   cart_page,
                                                   checkout_page,
                                                   log_in_with_valid_credentials):
        # GIVEN: The user is logged in, and adds elements from the list to the cart
        self._login_add_n_products_and_check_products_in_cart(product_page,
                                                              cart_page,
                                                              log_in_with_valid_credentials,
                                                              2)

        # WHEN: The user sends the checkout form
        self._go_to_checkout_form_fill_it_and_go_to_next_step(cart_page,
                                                              checkout_page)
        checkout_page.click_an_element(checkout_page.finish_button)

        # THEN: A confirmation view is displayed for the user
        Assertions.expect_item_to_be_visible(checkout_page.checkout_check_icon,
                                             "Checkout check icon " + AssertionErrors.GeneralErrorMessages.IS_NOT_VISIBLE)
        Assertions.expect_item_to_be_visible(checkout_page.confirmation_text,
                                             "Confirmation text " + AssertionErrors.GeneralErrorMessages.IS_NOT_VISIBLE)
        Assertions.expect_item_to_be_visible(checkout_page.confirmation_title,
                                             "Confirmation title " + AssertionErrors.GeneralErrorMessages.IS_NOT_VISIBLE)

        confirmation_title = checkout_page.extract_text_from_element(checkout_page.confirmation_title)
        confirmation_text = checkout_page.extract_text_from_element(checkout_page.confirmation_text)

        assert confirmation_title == CheckoutMessages.CHECKOUT_TITLE, \
            AssertionErrors.CheckoutPage.CONFIRMATION_TITLE_IS_NOT_CORRECT

        assert confirmation_text == CheckoutMessages.CHECKOUT_TEXT, \
            AssertionErrors.CheckoutPage.CONFIRMATION_TEXT_IS_NOT_CORRECT

    @pytest.mark.parametrize("checkout_form_fill_out_type, expected_error", [
        ("every_entry_blank", CheckoutFormErrorMessages.ERROR_FIRST_NAME_REQUIRED),
        ("only_lastname", CheckoutFormErrorMessages.ERROR_FIRST_NAME_REQUIRED),
        ("only_name", CheckoutFormErrorMessages.ERROR_LAST_NAME_REQUIRED),
        ("name_and_lastname", CheckoutFormErrorMessages.ERROR_POSTAL_CODE_REQUIRED)
    ])
    def test_checkout_form_errors(self,
                                  checkout_form_states,
                                  product_page,
                                  cart_page,
                                  checkout_page,
                                  checkout_form_fill_out_type,
                                  expected_error,
                                  log_in_with_valid_credentials):
        first_name, last_name, postal_code = checkout_form_states[checkout_form_fill_out_type]

        # GIVEN: The user is logged in, and adds elements from the list to the cart
        self._login_add_n_products_and_check_products_in_cart(product_page,
                                                              cart_page,
                                                              log_in_with_valid_credentials,
                                                              2)

        # WHEN: The user sends the checkout form
        cart_page.click_checkout_button()
        checkout_page.fill_checkout_form(first_name, last_name, postal_code)
        checkout_page.click_continue_button()

        # THEN: The user must see the proper error message indicating the missing checkout form fields
        get_error_message_text = checkout_page.extract_text_from_element(checkout_page.error_message)

        assert get_error_message_text == expected_error, \
            AssertionErrors.GeneralErrorMessages.ERROR_MESSAGE_IS_NOT_CORRECT
