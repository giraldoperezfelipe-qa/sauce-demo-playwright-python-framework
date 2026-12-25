from playwright.sync_api import expect

from util.constants import ProductFilterOptions
from util.constants import AssertionErrors
from assertions.assertions import Assertions
from helper.helpers import add_n_products_to_cart_and_retrieve_them


class TestProductPage:
    @staticmethod
    def login_and_add_n_products_to_cart(number_of_products,
                                         product_page,
                                         log_in_with_valid_credentials):
        log_in_with_valid_credentials()
        add_n_products_to_cart_and_retrieve_them(product_page, number_of_products, False)

    def test_adding_one_element_to_the_cart(self,
                                            authentication_page,
                                            user_credentials,
                                            product_page,
                                            log_in_with_valid_credentials):
        # GIVEN: The user is logged in the product page
        # WHEN: The user adds an item from the list to the cart
        # THEN: The shopping cart has 1 new product
        self.login_and_add_n_products_to_cart(1, product_page, log_in_with_valid_credentials)

    def test_adding_two_elements_to_the_cart(self,
                                             authentication_page,
                                             user_credentials,
                                             product_page,
                                             log_in_with_valid_credentials):
        # GIVEN: The user is logged in the product page
        # WHEN: The user adds two items from the list to the cart
        # THEN: The shopping cart has 2 new products
        self.login_and_add_n_products_to_cart(2, product_page, log_in_with_valid_credentials)

    def test_item_still_in_the_cart_after_logout(self,
                                                 authentication_page,
                                                 user_credentials,
                                                 product_page,
                                                 log_in_with_valid_credentials):
        products_to_add = 1

        # GIVEN: The user is logged in the product page
        # AND: The user has added an item to the shopping cart
        self.login_and_add_n_products_to_cart(products_to_add, product_page, log_in_with_valid_credentials)

        # AND: The user logs out
        authentication_page.logout()

        # WHEN: THe user logs again in his account
        log_in_with_valid_credentials()

        # THEN: The shopping cart still has 1 product added
        cart_counter_text = product_page.extract_text_from_element(product_page.cart_items_counter)
        assert cart_counter_text == str(products_to_add), \
            AssertionErrors.ProductPage.CART_COUNTER_DOES_NOT_MATCH_PRODUCTS_ADDED

    def test_item_must_not_be_in_other_user_cart(self,
                                                 authentication_page,
                                                 user_credentials,
                                                 product_page,
                                                 log_in_with_valid_credentials):
        # GIVEN: The user is logged in the product page
        # AND: The user has added an item to the shopping cart
        self.login_and_add_n_products_to_cart(1, product_page, log_in_with_valid_credentials)

        # AND: The user logs out
        authentication_page.logout()

        # WHEN: Another user logs in
        authentication_page.login("problem_user", "secret_sauce")

        # THEN: The shopping cart must be empty
        Assertions.expect_item_to_be_visible(product_page.cart_icon,
                                             AssertionErrors.ProductPage.CART_ICON_MUST_BE_VISIBLE)
        expect(
            product_page.cart_items_counter,
            AssertionErrors.ProductPage.CART_MUST_BE_EMPTY_FOR_ANOTHER_ACCOUNT
        ).not_to_be_visible()

    def test_a_to_z_product_filter(self,
                                   authentication_page,
                                   user_credentials,
                                   product_page,
                                   log_in_with_valid_credentials):
        # GIVEN: The user is logged in the product page
        log_in_with_valid_credentials()

        # WHEN: The user sorts the products by name from A to Z
        product_page.select_filter_option(ProductFilterOptions.NAME_A_TO_Z)

        # THEN: The items must be sorted by name from A to Z
        product_names_list = product_page.get_product_names_list()

        assert product_names_list == sorted(product_names_list), \
            f"List is not sorted A to Z: {product_names_list}"

    def test_z_to_a_product_filter(self,
                                   authentication_page,
                                   user_credentials,
                                   product_page,
                                   log_in_with_valid_credentials):
        # GIVEN: The user is logged in the product page
        log_in_with_valid_credentials()

        # WHEN: The user sorts the products by name from Z to A
        product_page.select_filter_option(ProductFilterOptions.NAME_Z_TO_A)

        # THEN: The items must be sorted by name from Z to A
        product_names_list = product_page.get_product_names_list()

        assert product_names_list == sorted(product_names_list, reverse=True), \
            f"List is not sorted Z to A: {product_names_list}"

    def test_low_to_high_price_product_filter(self,
                                              authentication_page,
                                              user_credentials,
                                              product_page,
                                              log_in_with_valid_credentials):
        # GIVEN: The user is logged in the product page
        log_in_with_valid_credentials()

        # WHEN: The user sorts the products by price from low to high
        product_page.select_filter_option(ProductFilterOptions.PRICE_LOW_TO_HIGH)

        # THEN: The items must be sorted from low to high by price
        items_prices_list_clean = product_page.get_items_price_list()

        for price in range(len(items_prices_list_clean) - 1):
            current_price = items_prices_list_clean[price]
            next_price = items_prices_list_clean[price + 1]

            # Assert that current price is less than, or equal, to the next price in the list
            assert current_price <= next_price, \
                f"Sort filter failed! {current_price} is greater than {next_price}"

    def test_high_to_low_price_product_filter(self,
                                              authentication_page,
                                              user_credentials,
                                              product_page,
                                              log_in_with_valid_credentials):
        # GIVEN: The user is logged in the product page
        log_in_with_valid_credentials()

        # WHEN: The user sorts the products by price from high to low
        product_page.select_filter_option(ProductFilterOptions.PRICE_HIGH_TO_LOW)

        # THEN: The items must be sorted from low to high by price
        items_prices_list_clean = product_page.get_items_price_list()

        for price in range(len(items_prices_list_clean) - 1):
            current_price = items_prices_list_clean[price]
            next_price = items_prices_list_clean[price + 1]

            # Assert that current price is less than, or equal, to the next price in the list
            assert current_price >= next_price, \
                f"Sort filter failed! {current_price} is greater than {next_price}"
