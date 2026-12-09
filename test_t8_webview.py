import pytest
import config
from pages.mydemo_home_page import MyDemoHomePage
from pages.mydemo_menu_page import MyDemoMenuPage
from pages.web_content_page import WebContentPage
from pages.webview_page import NATIVE_CONTEXT, WebViewPage
pytestmark = pytest.mark.t8
BASE_URL = config.WEBVIEW_TEST_URL.rstrip("/")
@pytest.fixture
def webview_page(mydemo_driver):
    MyDemoHomePage(mydemo_driver).open_menu()
    MyDemoMenuPage(mydemo_driver).open_webview()
    page = WebViewPage(mydemo_driver)
    page.load_url(config.WEBVIEW_TEST_URL)
    return page
def test_webview_context_and_page(webview_page):
    assert webview_page.current_context == NATIVE_CONTEXT
    webview = webview_page.switch_to_webview()
    webview_page.wait_url_contains(BASE_URL)
    assert webview_page.current_context == webview
    assert "the-internet" in webview_page.current_url
    assert webview_page.title != ""
def test_click_link_by_text_and_return_native(mydemo_driver, webview_page):
    webview = webview_page.switch_to_webview()
    assert webview_page.current_context == webview
    webview_page.wait_url_contains(BASE_URL)
    WebContentPage(mydemo_driver).click_form_authentication_link()
    webview_page.wait_url_contains("login")
    assert "login" in webview_page.current_url
    assert webview_page.title != ""
    webview_page.switch_to_native()
    assert webview_page.current_context == NATIVE_CONTEXT
def test_webview_can_read_current_url(webview_page):
    webview_page.switch_to_webview()
    webview_page.wait_url_contains(BASE_URL)
    current_url = webview_page.current_url
    assert current_url.startswith("https://")
    assert "the-internet.herokuapp.com" in current_url
