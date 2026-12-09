from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from .base_page import BasePage


class DropdownPage(BasePage):
    URL = "https://the-internet.herokuapp.com/dropdown"
    DROPDOWN = (By.ID, "dropdown")

    def load(self):
        self.open(self.URL)

    def choose_option(self, value):
        Select(self.find(self.DROPDOWN)).select_by_value(value)

    def selected_value(self):
        return Select(self.find(self.DROPDOWN)).first_selected_option.get_attribute(
            "value"
        )
