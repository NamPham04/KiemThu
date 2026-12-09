import os
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
SCREENSHOT_DIR = os.path.join(ROOT_DIR, "reports", "screenshots")
APPIUM_URL = os.getenv("APPIUM_URL", "http://127.0.0.1:4723")
DEVICE_NAME = os.getenv("ANDROID_DEVICE_NAME")
SWAG_PACKAGE = "com.swaglabsmobileapp"
SWAG_ACTIVITY = os.getenv("SWAGLABS_ACTIVITY", "com.swaglabsmobileapp.SplashActivity")
SWAGLABS_APK = os.getenv("SWAGLABS_APK")
MYDEMO_PACKAGE = "com.saucelabs.mydemoapp.android"
MYDEMO_ACTIVITY = "com.saucelabs.mydemoapp.android.view.activities.SplashActivity"
MYDEMO_APK = os.getenv("MYDEMO_APK")
STANDARD_USER = "standard_user"
PASSWORD = "secret_sauce"
WEBVIEW_TEST_URL = "https://the-internet.herokuapp.com/"
DEFAULT_TIMEOUT = 15
WEBVIEW_TIMEOUT = 30
