from pages.login_page import LoginPage


def test_login_success(driver):
    page = LoginPage(driver)
    page.load()
    page.login("tomsmith", "SuperSecretPassword!")
    assert "You logged into a secure area!" in page.message()


def test_login_wrong_password(driver):
    page = LoginPage(driver)
    page.load()
    page.login("tomsmith", "wrong-password")
    assert "Your password is invalid!" in page.message()
