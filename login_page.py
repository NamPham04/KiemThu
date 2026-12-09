from locators import LoginLocators as L
from .base_page import BasePage
class LoginPage(BasePage):
    def wait_loaded(self):
        return self.find_visible(L.USERNAME)
    def tap_username(self):
        self.click(L.USERNAME)
    def type_username(self, text, click_first=False):
        return self.type_text(L.USERNAME, text, click_first)
    def type_password(self, text, click_first=False):
        return self.type_text(L.PASSWORD, text, click_first)
    def tap_login(self):
        self.click(L.LOGIN_BUTTON)
    def login(self, username, password):
        self.type_username(username)
        self.type_password(password)
        self.hide_keyboard_safely()
        self.tap_login()
