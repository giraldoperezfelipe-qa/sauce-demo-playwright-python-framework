from playwright.sync_api import expect


class Assertions:
    @staticmethod
    def expect_item_to_have_text(item_locator,
                                 expected_text,
                                 error_message_if_failed):
        expect(item_locator, error_message_if_failed).to_have_text(expected_text)
