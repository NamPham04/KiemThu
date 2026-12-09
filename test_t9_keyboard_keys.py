import os
import pytest
import config
from pages.cart_page import CartPage
from pages.checkout_info_page import CheckoutInfoPage
from pages.products_page import ProductsPage
pytestmark = pytest.mark.t9
def test_login_keyboard_and_keys(driver, login_page):
    login_page.type_username(config.STANDARD_USER, click_first=True)
    assert login_page.is_keyboard_shown() is True
    login_page.press_tab()
    login_page.type_password(config.PASSWORD, click_first=True)
    login_page.hide_keyboard()
    login_page.wait_keyboard_hidden()
    assert login_page.is_keyboard_shown() is False
    login_page.tap_login()
    assert ProductsPage(driver).is_cart_displayed()
def test_checkout_with_device_keys(driver, products_page):
    products_page.add_first_item_to_cart()
    products_page.open_cart()
    CartPage(driver).tap_checkout()
    info = CheckoutInfoPage(driver)
    info.fill_info_with_tab("An", "Nguyen", "100000")
    assert info.is_keyboard_shown() is True
    info.hide_keyboard()
    screenshot = info.take_screenshot("checkout_info.png")
    assert os.path.isfile(screenshot)
    info.tap_continue()
def test_back_key(login_page):
    login_page.tap_username()
    login_page.press_back_key()
    login_page.wait_keyboard_hidden()
    assert login_page.is_keyboard_shown() is False
