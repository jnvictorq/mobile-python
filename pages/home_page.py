from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_menu(self):
        self.wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "open menu"))
        ).click()

    def go_to_login(self):
        self.wait.until(
            EC.element_to_be_clickable((AppiumBy.XPATH, "//*[contains(@text,'Log')]"))
        ).click()

    def go_to_cart(self):
        self.wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "cart badge"))
        ).click()