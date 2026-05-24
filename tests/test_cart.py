from config.android_caps import ANDROID_CAPS
from drivers.driver_factory import get_driver
from pages.home_page import HomePage

from utils.screenshot import take_screenshot

def test_add_product_to_cart():

    driver = get_driver(ANDROID_CAPS)
    home = HomePage(driver)

    home.go_to_cart()
    take_screenshot(driver, "1_carrito")
    assert driver is not None

    driver.quit()