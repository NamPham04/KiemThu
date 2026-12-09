from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Cac thao tac dung chung cho cac trang."""

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def find(self, locator):
        return self.wait.until(
            lambda driver: driver.find_element(*locator)
        )

    def click(self, locator):
        self.find(locator).click()

    def get_text(self, locator):
        return self.find(locator).text
