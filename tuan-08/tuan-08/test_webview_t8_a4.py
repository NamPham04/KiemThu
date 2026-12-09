"""
T8 - A4: WebView trong ung dung My Demo App (Android).

Cai dat:
    pip install -r requirements.txt

Chay:
    1. Mo Appium server: appium
    2. Bat emulator hoac cam may Android.
    3. Chay: pytest -v
"""

import time

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


APPIUM_URL = "http://127.0.0.1:4723"
APP_PACKAGE = "com.saucelabs.mydemoapp.android"
APP_ACTIVITY = (
    "com.saucelabs.mydemoapp.android.view.activities.SplashActivity"
)
TEST_URL = "https://the-internet.herokuapp.com/"
LINK_TEXT = "Form Authentication"


@pytest.fixture(scope="function")
def driver():
    """Tao va dong Appium driver cho moi test."""
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.app_package = APP_PACKAGE
    options.app_activity = APP_ACTIVITY
    options.no_reset = False
    options.set_capability("appium:chromedriverAutodownload", True)
    options.set_capability("appium:newCommandTimeout", 120)

    drv = webdriver.Remote(APPIUM_URL, options=options)
    yield drv
    drv.quit()


@pytest.fixture(scope="function")
def wait(driver):
    return WebDriverWait(driver, 30)


def open_webview_screen(driver, wait):
    """Mo Menu -> WEBVIEW va nap trang kiem thu."""
    wait.until(
        lambda d: d.find_element(
            AppiumBy.ACCESSIBILITY_ID, "open menu"
        )
    ).click()

    wait.until(
        lambda d: d.find_element(
            AppiumBy.ACCESSIBILITY_ID, "menu item webview"
        )
    ).click()

    url_input = wait.until(
        lambda d: d.find_element(
            AppiumBy.ID, f"{APP_PACKAGE}:id/urlET"
        )
    )
    url_input.clear()
    url_input.send_keys(TEST_URL)

    driver.find_element(
        AppiumBy.ID, f"{APP_PACKAGE}:id/goBtn"
    ).click()


def switch_to_webview(driver, wait):
    """Cho WEBVIEW xuat hien va chuyen context."""
    wait.until(
        lambda d: any("WEBVIEW" in context for context in d.contexts),
        message="Khong tim thay WEBVIEW context",
    )

    webview_contexts = [
        context for context in driver.contexts if "WEBVIEW" in context
    ]
    webview = webview_contexts[-1]
    driver.switch_to.context(webview)

    assert driver.current_context == webview
    return webview


def test_webview_context_and_page(driver, wait):
    """Kiem tra mo trang web va thong tin context."""
    open_webview_screen(driver, wait)

    assert "NATIVE_APP" == driver.context
    webview = switch_to_webview(driver, wait)

    wait.until(lambda d: TEST_URL.rstrip("/") in d.current_url)

    assert driver.current_context == webview
    assert "the-internet" in driver.current_url
    assert driver.title != ""


def test_click_link_by_text_and_return_native(driver, wait):
    """Click Form Authentication bang LINK_TEXT va quay lai native."""
    open_webview_screen(driver, wait)
    switch_to_webview(driver, wait)

    wait.until(lambda d: TEST_URL.rstrip("/") in d.current_url)

    link = wait.until(
        lambda d: d.find_element(By.LINK_TEXT, LINK_TEXT)
    )
    link.click()

    wait.until(lambda d: "login" in d.current_url)
    assert "login" in driver.current_url
    assert driver.title != ""

    driver.switch_to.context("NATIVE_APP")
    assert driver.current_context == "NATIVE_APP"


def test_webview_can_read_current_url(driver, wait):
    """Kiem tra current_url sau khi nap trang trong WebView."""
    open_webview_screen(driver, wait)
    switch_to_webview(driver, wait)

    wait.until(lambda d: TEST_URL.rstrip("/") in d.current_url)

    current_url = driver.current_url
    assert current_url.startswith("https://")
    assert "the-internet.herokuapp.com" in current_url
