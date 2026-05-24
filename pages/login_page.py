from appium.webdriver.common.appiumby import AppiumBy

class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    def login(self, user, password):

        username_field = self.driver.find_element(
            AppiumBy.ACCESSIBILITY_ID,
            "Username input field"
        )
        username_field.clear()
        username_field.send_keys(user)

        password_field = self.driver.find_element(
            AppiumBy.ACCESSIBILITY_ID,
            "Password input field"
        )
        password_field.clear()
        password_field.send_keys(password)

        login_button = self.driver.find_element(
            AppiumBy.ACCESSIBILITY_ID,
            "Login button"
        )
        login_button.click()