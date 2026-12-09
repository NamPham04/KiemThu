from pages.dropdown_page import DropdownPage


def test_select_option_1(driver):
    page = DropdownPage(driver)
    page.load()
    page.choose_option("1")
    assert page.selected_value() == "1"


def test_select_option_2(driver):
    page = DropdownPage(driver)
    page.load()
    page.choose_option("2")
    assert page.selected_value() == "2"
