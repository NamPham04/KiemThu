import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
import config
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
def _base_options(app_package, app_activity, apk=None):
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.app_package = app_package
    options.app_activity = app_activity
    options.no_reset = False
    if config.DEVICE_NAME:
        options.device_name = config.DEVICE_NAME
    if apk:
        options.app = apk
    return options
@pytest.fixture
def driver():
    options = _base_options(config.SWAG_PACKAGE, config.SWAG_ACTIVITY, config.SWAGLABS_APK)
    options.auto_grant_permissions = True
    options.app_wait_activity = "*"
    options.app_wait_duration = 60000
    options.set_capability("appium:adbExecTimeout", 60000)
    options.set_capability("appium:uiautomator2ServerLaunchTimeout", 90000)
    options.set_capability("appium:newCommandTimeout", 300)
    drv = webdriver.Remote(config.APPIUM_URL, options=options)
    yield drv
    drv.quit()
@pytest.fixture
def mydemo_driver():
    options = _base_options(config.MYDEMO_PACKAGE, config.MYDEMO_ACTIVITY, config.MYDEMO_APK)
    options.set_capability("appium:chromedriverAutodownload", True)
    options.set_capability("appium:newCommandTimeout", 120)
    drv = webdriver.Remote(config.APPIUM_URL, options=options)
    yield drv
    drv.quit()
@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.wait_loaded()
    return page
@pytest.fixture
def products_page(driver, login_page):
    login_page.login(config.STANDARD_USER, config.PASSWORD)
    page = ProductsPage(driver)
    page.wait_loaded()
    return page
