import os
from appium.webdriver.extensions.android.nativekey import AndroidKey
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import config
class BasePage:
    def __init__(self, driver, timeout=config.DEFAULT_TIMEOUT):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)
    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))
    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    def find_all(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))
    def count(self, locator):
        return len(self.driver.find_elements(*locator))
    def is_displayed(self, locator):
        return self.find(locator).is_displayed()
    def click(self, locator):
        self.find_visible(locator).click()
    def type_text(self, locator, text, click_first=False):
        element = self.find_visible(locator)
        if click_first:
            element.click()
        element.send_keys(text)
        return element
    @property
    def session_id(self):
        return self.driver.session_id
    def capability(self, name, default=None):
        return self.driver.capabilities.get(name, default)
    def back(self):
        self.driver.back()
    def press_back_key(self):
        self.driver.press_keycode(AndroidKey.BACK)
    def press_tab(self):
        self.driver.press_keycode(AndroidKey.TAB)
    def type_into_active_element(self, text):
        self.driver.switch_to.active_element.send_keys(text)
    def is_keyboard_shown(self):
        return self.driver.is_keyboard_shown()
    def hide_keyboard(self):
        self.driver.hide_keyboard()
    def hide_keyboard_safely(self):
        try:
            self.driver.hide_keyboard()
        except Exception:
            pass
    def wait_keyboard_hidden(self, timeout=8):
        WebDriverWait(self.driver, timeout).until(
            lambda d: not d.is_keyboard_shown(),
            message="Ban phim ao van con hien sau %s giay" % timeout,
        )
    def take_screenshot(self, filename):
        os.makedirs(config.SCREENSHOT_DIR, exist_ok=True)
        path = os.path.join(config.SCREENSHOT_DIR, filename)
        self.driver.save_screenshot(path)
        return path
