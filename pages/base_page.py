from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    @staticmethod
    def extract_text_from_element(item_selector):
        return item_selector.inner_text().strip()

    @staticmethod
    def click_an_element(element):
        element.click()

    @staticmethod
    def wait_for_element_to_be_visible(locator):
        locator.wait_for(state="visible")

    @staticmethod
    def get_each_item_info_from_list(items_list,
                                     item_name_locator,
                                     item_description_locator):
        items_info = []

        for index in range(len(items_list)):
            item = items_list[index]
            item_name_text = item.locator(item_name_locator).inner_text().strip()
            item_description_text = item.locator(item_description_locator).inner_text().strip()
            items_info.append((item_name_text, item_description_text))

        # Sort by the first value (title), using lowercase to compare
        return sorted(items_info, key=lambda pair: pair[0].casefold())
