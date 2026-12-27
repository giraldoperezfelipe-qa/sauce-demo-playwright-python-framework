class ProductFilterOptions:
    PRICE_LOW_TO_HIGH = "lohi"
    PRICE_HIGH_TO_LOW = "hilo"
    NAME_A_TO_Z = "az"
    NAME_Z_TO_A = "za"


class CheckoutFormInfo:
    FIRST_NAME = "John"
    LAST_NAME = "Doe"
    ZIP_CODE = "82718"


class CheckoutMessages:
    CHECKOUT_TITLE = "Thank you for your order!"
    CHECKOUT_TEXT = "Your order has been dispatched, and will arrive just as fast as the pony can get there!"


class AuthenticationErrorMessages:
    ERROR_INVALID_CREDENTIALS = "Epic sadface: Username and password do not match any user in this service"
    ERROR_USERNAME_REQUIRED = "Epic sadface: Username is required"
    ERROR_PASSWORD_REQUIRED = "Epic sadface: Password is required"
    ERROR_USER_LOCKED = "Epic sadface: Sorry, this user has been locked out."
    ERROR_ACCESSING_INVENTORY_NOT_LOGGED_IN = "Epic sadface: You can only access '/inventory.html' when you are logged in."


class CheckoutFormErrorMessages:
    ERROR_FIRST_NAME_REQUIRED = "Error: First Name is required"
    ERROR_LAST_NAME_REQUIRED = "Error: Last Name is required"
    ERROR_POSTAL_CODE_REQUIRED = "Error: Postal Code is required"


class Urls:
    CART_URL = "https://www.saucedemo.com/cart.html"


class AssertionErrors:
    class GeneralErrorMessages:
        IS_VISIBLE = "is visible, please check."
        IS_NOT_VISIBLE = "is not visible, please check."
        ERROR_MESSAGE_IS_NOT_CORRECT = \
            "Error message displayed is not correct, please check. It was: "
        ITEMS_IN_CONTAINER_ARE_NOT_THE_SAME_IN_EXPECTED_LIST = \
            "Items inside the {comparison} aren't the same ones from {expected} list, please check."

    class AuthenticationPage:
        PRODUCTS_TITLE_HAS_OTHER_TEXT = \
            "Products title in landing page has a different text from expected, please check."

    class CartPage:
        CART_PAGE_URL_DOES_NOT_MATCH = "Cart page URL doesn't match, please check."
        NUMBER_OF_PRODUCTS_IN_CART_DOES_NOT_MATCH = \
            "Number of products in cart doesn't match with expected products added, please check."

    class CheckoutPage:
        ITEM_NAME_IN_CHECKOUT_IS_NOT_THE_SAME_IN_PRODUCT_LIST = \
            "Item name inside the checkout is not the same one for the product in list"
        ITEM_DESCRIPTION_IN_CHECKOUT_IS_NOT_THE_SAME_IN_PRODUCT_LIST = \
            "Item description inside the checkout is not the same one for the product in list"
        CONFIRMATION_TITLE_IS_NOT_CORRECT = "Confirmation title is not correct, please check."
        CONFIRMATION_TEXT_IS_NOT_CORRECT = "Confirmation text is not correct, please check."

    class ProductPage:
        CART_COUNTER_DOES_NOT_MATCH_PRODUCTS_ADDED = \
            "Cart counter doesn't match with the number of products added, please check."
        CART_MUST_BE_EMPTY_FOR_ANOTHER_ACCOUNT = \
            "The cart should be empty, this account never added any product to the cart."
        CART_ICON_MUST_BE_VISIBLE = "Cart icon must be visible, please check."
        ALPHABETICALLY_NOT_SORTED = "List is not sorted {relation}: {output_list}"
        NOT_SORTED_BY_PRICE = "Sort filter failed! Is not sorted as Price({relation})"
