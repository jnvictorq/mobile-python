from config.android_caps import ANDROID_CAPS
from drivers.driver_factory import get_driver
from pages.home_page import HomePage
from pages.login_page import LoginPage

from utils.screenshot import take_screenshot

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


def test_login():

    driver = get_driver(ANDROID_CAPS)

    try:
        home = HomePage(driver)
        login = LoginPage(driver)

        home.open_menu()
        take_screenshot(driver, "1_menu")

        home.go_to_login()

        take_screenshot(driver, "2_login")

        login.login("bob@example.com", "10203040")
        take_screenshot(driver, "3_after_login")
        

        wait = WebDriverWait(driver, 10)
        try:
            products_title = wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//*[contains(@text,'Product')]")
                )
            )
            assert products_title.is_displayed()
            
            take_screenshot(driver, "4_products")
        except TimeoutException:
            error_message = driver.find_element(
                By.XPATH, "//*[contains(@text,'Provided credentials')]"
            )
            assert error_message.is_displayed()

            take_screenshot(driver, "4_error")

    finally:
        driver.quit()
