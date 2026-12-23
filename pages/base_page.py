from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    @staticmethod
    def _extract_text_from_element(item_selector):
        return item_selector.inner_text().strip()

    @staticmethod
    def _extract_text_from_elements(elements, item_selector):
        return [
            element.locator(item_selector).inner_text().strip()
            for element in elements
        ]

    @staticmethod
    def _click_an_element(element):
        element.click()

    @staticmethod
    def _wait_for_element_to_be_visible(locator):
        locator.wait_for(state="visible")
