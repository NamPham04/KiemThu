import config
from locators import MyDemoMenuLocators as L
from .base_page import BasePage
class MyDemoMenuPage(BasePage):
    def __init__(self, driver, timeout=config.WEBVIEW_TIMEOUT):
        super().__init__(driver, timeout)
    def open_webview(self):
        self.click(L.WEBVIEW_ITEM)
