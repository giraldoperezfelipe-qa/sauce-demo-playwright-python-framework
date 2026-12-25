import pytest

from assertions.assertions import Assertions
from helper.helpers import add_product_to_cart_and_retrieve_its_info
from util.constants import (
    AssertionErrors,
    CheckoutFormInfo,
    CheckoutMessages,
    CheckoutFormErrorMessages
)


class TestCheckoutPage:
    def test_send_checkout_form(self,
                                authentication_page,
                                user_credentials,
                                product_page,
                                cart_page,
                                checkout_page,
                                log_in_with_valid_credentials):
        # GIVEN: The user is logged in the product page
        log_in_with_valid_credentials()

        # AND: The user adds an element from the list to the cart
        add_n_products_to_cart_and_retrieve_them(product_page, 2)

        item_name_in_product_list, item_description_in_product_list = \
            (add_product_to_cart_and_retrieve_its_info(product_page,
                                                       "1",
                                                       True)
             )

        product_page.click_cart_icon()

        # WHEN: The user sends the checkout form
        cart_page.click_checkout_button()
        checkout_page.fill_checkout_form(CheckoutFormInfo.FIRST_NAME,
                                         CheckoutFormInfo.LAST_NAME,
                                         CheckoutFormInfo.ZIP_CODE)
        checkout_page.click_continue_button()

        item_name_in_checkout = checkout_page.extract_text_from_element(checkout_page.product_name)
        item_description_in_checkout = checkout_page.extract_text_from_element(checkout_page.product_description)

        assert item_name_in_product_list == item_name_in_checkout, \
            AssertionErrors.CheckoutPage.ITEM_NAME_IN_CHECKOUT_IS_NOT_THE_SAME_IN_PRODUCT_LIST

        assert item_description_in_product_list == item_description_in_checkout, \
            AssertionErrors.CheckoutPage.ITEM_DESCRIPTION_IN_CHECKOUT_IS_NOT_THE_SAME_IN_PRODUCT_LIST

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
                                  authentication_page,
                                  user_credentials,
                                  checkout_form_states,
                                  product_page,
                                  cart_page,
                                  checkout_page,
                                  checkout_form_fill_out_type,
                                  expected_error,
                                  log_in_with_valid_credentials):
        first_name, last_name, postal_code = checkout_form_states[checkout_form_fill_out_type]

        # GIVEN: The user is logged in the product page
        log_in_with_valid_credentials()

        # AND: The user adds an element from the list to the cart
        add_product_to_cart_and_retrieve_its_info(product_page, "1", False)
        product_page.click_cart_icon()

        # WHEN: The user sends the checkout form
        cart_page.click_checkout_button()
        checkout_page.fill_checkout_form(first_name, last_name, postal_code)
        checkout_page.click_continue_button()

        # THEN: The user must see the proper error message indicating the missing checkout form fields
        get_error_message_text = checkout_page.extract_text_from_element(checkout_page.error_message)

        assert get_error_message_text == expected_error, \
            AssertionErrors.AuthenticationPage.PRODUCTS_TITLE_HAS_OTHER_TEXT
