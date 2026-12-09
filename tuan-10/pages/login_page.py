from selenium.webdriver.common.by import By
from .base_page import BasePage


class LoginPage(BasePage):
    URL = "https://the-internet.herokuapp.com/login"

    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH_MESSAGE = (By.ID, "flash")
    SECURE_AREA = (By.ID, "flash")

    def load(self):
        self.open(self.URL)

    def login(self, username, password):
        self.find(self.USERNAME).clear()
        self.find(self.USERNAME).send_keys(username)
        self.find(self.PASSWORD).clear()
        self.find(self.PASSWORD).send_keys(password)
        self.click(self.LOGIN_BUTTON)

    def message(self):
        return self.get_text(self.FLASH_MESSAGE)
