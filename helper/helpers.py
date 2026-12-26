from util.constants import AssertionErrors


def login_and_add_n_products_to_cart(number_of_products,
                                     product_page,
                                     log_in_with_valid_credentials):
    log_in_with_valid_credentials()
    add_n_products_to_cart_and_retrieve_them(product_page, number_of_products, False)


def add_n_products_to_cart_and_retrieve_them(product_page,
                                             number_of_products_to_add,
                                             retrieve_added_products):
    random_items_to_add = product_page.pick_random_n_products(number_of_products_to_add)
    product_page.add_items_to_cart(random_items_to_add)

    product_page.wait_for_first_inventory_item_to_be_visible()
    cart_counter_text = product_page.extract_text_from_element(product_page.cart_items_counter)
    assert cart_counter_text == str(number_of_products_to_add), \
        AssertionErrors.ProductPage.CART_COUNTER_DOES_NOT_MATCH_PRODUCTS_ADDED

    if retrieve_added_products:
        return random_items_to_add
    return None


def extract_text_from_elements(elements, item_selector):
    return [
        element.locator(item_selector).inner_text().strip()
        for element in elements
    ]
