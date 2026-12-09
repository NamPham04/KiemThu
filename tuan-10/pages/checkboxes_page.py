from selenium.webdriver.common.by import By
from .base_page import BasePage


class CheckboxesPage(BasePage):
    URL = "https://the-internet.herokuapp.com/checkboxes"
    CHECKBOXES = (By.CSS_SELECTOR, "#checkboxes input[type='checkbox']")

    def load(self):
        self.open(self.URL)

    def checkbox_states(self):
        return [item.is_selected() for item in self.wait.until(
            lambda driver: driver.find_elements(*self.CHECKBOXES)
        )]

    def set_checkbox(self, index, checked):
        items = self.wait.until(
            lambda driver: driver.find_elements(*self.CHECKBOXES)
        )
        if items[index].is_selected() != checked:
            items[index].click()
