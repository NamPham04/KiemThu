from locators import CartLocators as L
from .base_page import BasePage
class CartPage(BasePage):
    def tap_checkout(self):
        self.click(L.CHECKOUT_BUTTON)
