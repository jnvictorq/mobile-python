from appium import webdriver
from appium.options.android import UiAutomator2Options


class BaseTest:

    def setup_method(self):

        options = UiAutomator2Options()

        options.platform_name = "Android"
        options.device_name = "Android Emulator"
        options.app = r"C:\mobile\MyDemoApp.apk"

        self.driver = webdriver.Remote(
            "http://127.0.0.1:4723",
            options=options
        )

    def teardown_method(self):

        if self.driver:
            self.driver.quit()