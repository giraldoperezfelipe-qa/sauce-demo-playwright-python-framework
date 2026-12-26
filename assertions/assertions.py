from playwright.sync_api import expect


class Assertions:
    @staticmethod
    def expect_item_to_be_visible(item_locator, error_message_if_failed):
        expect(item_locator, error_message_if_failed).to_be_visible()

    @staticmethod
    def expect_item_to_not_be_visible(item_locator, error_message_if_failed):
        expect(item_locator, error_message_if_failed).not_to_be_visible()
