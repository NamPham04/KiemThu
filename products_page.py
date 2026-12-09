from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait
from locators import ProductsLocators as L
from .base_page import BasePage
class ProductsPage(BasePage):
    def wait_loaded(self):
        return self.find(L.TITLE)
    def is_title_displayed(self):
        return self.is_displayed(L.TITLE)
    def is_screen_displayed(self):
        return self.is_displayed(L.SCREEN)
    def is_cart_displayed(self):
        return self.find_visible(L.CART).is_displayed()
    def open_menu(self):
        self.click(L.MENU_BUTTON)
    def add_first_item_to_cart(self):
        self.click(L.ADD_TO_CART)
    def open_cart(self):
        self.click(L.CART)
    def tap_toggle(self):
        self.click(L.TOGGLE)
    def item_count(self):
        return self.count(L.ITEM)
    def first_item_width(self):
        return self.find_all(L.ITEM)[0].size["width"]
    def _read_first_width(self):
        items = self.driver.find_elements(*L.ITEM)
        if not items:
            return None
        try:
            return items[0].size["width"]
        except StaleElementReferenceException:
            return None
    def wait_width_changed(self, old_width, timeout=10):
        def changed(_):
            width = self._read_first_width()
            return width is not None and width != old_width
        WebDriverWait(self.driver, timeout, poll_frequency=0.5).until(
            changed, message="Chieu rong san pham khong doi sau %s giay" % timeout
        )
    def wait_width_stable(self, reads=3, poll=0.5, timeout=10):
        state = {"last": None, "same": 0}
        def stable(_):
            width = self._read_first_width()
            if width is None:
                state["last"], state["same"] = None, 0
                return False
            if width == state["last"]:
                state["same"] += 1
            else:
                state["last"], state["same"] = width, 0
            return state["same"] >= reads - 1
        WebDriverWait(self.driver, timeout, poll_frequency=poll).until(
            stable, message="Chieu rong san pham khong on dinh sau %s giay" % timeout
        )
        return state["last"]
    def toggle_and_wait(self, old_width):
        self.tap_toggle()
        self.wait_width_changed(old_width)
        return self.wait_width_stable()
