import config
from locators import WebViewScreenLocators as L
from .base_page import BasePage
NATIVE_CONTEXT = "NATIVE_APP"
class WebViewPage(BasePage):
    def __init__(self, driver, timeout=config.WEBVIEW_TIMEOUT):
        super().__init__(driver, timeout)
    def load_url(self, url):
        field = self.find(L.URL_INPUT)
        field.clear()
        field.send_keys(url)
        self.click(L.GO_BUTTON)
    @property
    def current_context(self):
        return self.driver.current_context
    def wait_for_webview_context(self):
        self.wait.until(
            lambda d: any("WEBVIEW" in c for c in d.contexts),
            message="Khong tim thay WEBVIEW context",
        )
    def switch_to_webview(self):
        self.wait_for_webview_context()
        webview = [c for c in self.driver.contexts if "WEBVIEW" in c][-1]
        self.driver.switch_to.context(webview)
        return webview
    def switch_to_native(self):
        self.driver.switch_to.context(NATIVE_CONTEXT)
    @property
    def current_url(self):
        return self.driver.current_url
    @property
    def title(self):
        return self.driver.title
    def wait_url_contains(self, text):
        self.wait.until(lambda d: text in d.current_url)
