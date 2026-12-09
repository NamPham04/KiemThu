import config
from locators import MyDemoHomeLocators as L
from .base_page import BasePage
class MyDemoHomePage(BasePage):
    def __init__(self, driver, timeout=config.WEBVIEW_TIMEOUT):
        super().__init__(driver, timeout)
    def open_menu(self):
        self.click(L.OPEN_MENU)
