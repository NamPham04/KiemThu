from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By
MYDEMO_PACKAGE = "com.saucelabs.mydemoapp.android"
class LoginLocators:
    USERNAME = (AppiumBy.ACCESSIBILITY_ID, "test-Username")
    PASSWORD = (AppiumBy.ACCESSIBILITY_ID, "test-Password")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")
class ProductsLocators:
    TITLE = (AppiumBy.XPATH, '//android.widget.TextView[@text="PRODUCTS"]')
    SCREEN = (AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS")
    MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-Menu")
    TOGGLE = (AppiumBy.ACCESSIBILITY_ID, "test-Toggle")
    ITEM = (AppiumBy.XPATH, '//*[@content-desc="test-Item"]')
    ADD_TO_CART = (AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART")
    CART = (AppiumBy.ACCESSIBILITY_ID, "test-Cart")
class MenuLocators:
    ALL_ITEMS = (AppiumBy.ACCESSIBILITY_ID, "test-ALL ITEMS")
class CartLocators:
    CHECKOUT_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-CHECKOUT")
class CheckoutInfoLocators:
    FIRST_NAME = (AppiumBy.ACCESSIBILITY_ID, "test-First Name")
    CONTINUE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-CONTINUE")
class MyDemoHomeLocators:
    OPEN_MENU = (AppiumBy.ACCESSIBILITY_ID, "open menu")
class MyDemoMenuLocators:
    WEBVIEW_ITEM = (AppiumBy.ACCESSIBILITY_ID, "menu item webview")
class WebViewScreenLocators:
    URL_INPUT = (AppiumBy.ID, f"{MYDEMO_PACKAGE}:id/urlET")
    GO_BUTTON = (AppiumBy.ID, f"{MYDEMO_PACKAGE}:id/goBtn")
class WebContentLocators:
    FORM_AUTH_LINK = (By.LINK_TEXT, "Form Authentication")
