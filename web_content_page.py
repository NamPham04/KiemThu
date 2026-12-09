import config
from locators import WebContentLocators as L
from .base_page import BasePage
class WebContentPage(BasePage):
    def __init__(self, driver, timeout=config.WEBVIEW_TIMEOUT):
        super().__init__(driver, timeout)
    def click_form_authentication_link(self):
        self.click(L.FORM_AUTH_LINK)
