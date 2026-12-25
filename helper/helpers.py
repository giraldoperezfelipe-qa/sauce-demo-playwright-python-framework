from playwright.sync_api import expect
from util.constants import AssertionErrors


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


def add_product_to_cart_and_retrieve_its_info \
                (product_page, products_amount, retrieve_its_info):
    random_item = product_page.pick_random_n_products()
    item_info = None

    # Get the item info, only if retrieve_its_info = true
    if retrieve_its_info:
        item_info = (product_page.extract_item_name(random_item), product_page.extract_item_description(random_item))

    product_page.add_to_cart_an_item(random_item)
    expect(product_page.get_cart_counter()).to_have_text(products_amount)

    # Return the item info, only if retrieve_its_info = true
    if retrieve_its_info:
        return item_info
    else:
        return None
