from locators import MenuLocators as L
from .base_page import BasePage
class MenuPage(BasePage):
    def wait_loaded(self):
        return self.find(L.ALL_ITEMS)
    def is_all_items_displayed(self):
        return self.is_displayed(L.ALL_ITEMS)
    def tap_all_items(self):
        self.find(L.ALL_ITEMS).click()
