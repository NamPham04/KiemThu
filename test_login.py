import pytest
import config
from pages.products_page import ProductsPage
pytestmark = pytest.mark.login
def test_dang_nhap_thanh_cong(driver, login_page):
    login_page.login(config.STANDARD_USER, config.PASSWORD)
    products = ProductsPage(driver)
    products.wait_loaded()
    assert products.is_title_displayed()
