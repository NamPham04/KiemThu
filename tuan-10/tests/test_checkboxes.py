from pages.checkboxes_page import CheckboxesPage


def test_checkbox_can_be_checked(driver):
    page = CheckboxesPage(driver)
    page.load()
    page.set_checkbox(0, True)
    assert page.checkbox_states()[0] is True


def test_checkbox_can_be_unchecked(driver):
    page = CheckboxesPage(driver)
    page.load()
    page.set_checkbox(1, False)
    assert page.checkbox_states()[1] is False
