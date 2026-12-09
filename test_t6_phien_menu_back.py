import pytest
from pages.base_page import BasePage
from pages.menu_page import MenuPage
pytestmark = pytest.mark.t6
def test_phien_appium(driver):
    page = BasePage(driver)
    print("session_id:", page.session_id)
    print("platformName:", page.capability("platformName"))
    print("deviceName:", page.capability("deviceName"))
    assert page.session_id
    assert page.capability("platformName", "").lower() == "android"
def test_menu_va_back(driver, products_page):
    products_page.open_menu()
    menu = MenuPage(driver)
    assert menu.is_all_items_displayed()
    menu.tap_all_items()
    assert products_page.is_title_displayed()
def test_nut_back(driver, products_page):
    products_page.open_menu()
    menu = MenuPage(driver)
    menu.wait_loaded()
    menu.back()
    assert products_page.is_screen_displayed()
