from locators import CheckoutInfoLocators as L
from .base_page import BasePage
class CheckoutInfoPage(BasePage):
    def fill_info_with_tab(self, first_name, last_name, zip_code):
        self.type_text(L.FIRST_NAME, first_name, click_first=True)
        self.press_tab()
        self.type_into_active_element(last_name)
        self.press_tab()
        self.type_into_active_element(zip_code)
    def tap_continue(self):
        self.click(L.CONTINUE_BUTTON)
