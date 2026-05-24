from appium import webdriver
from appium.options.android import UiAutomator2Options

def get_driver(capabilities):

    options = UiAutomator2Options()

    options.set_capability("platformName", capabilities["platformName"])
    options.set_capability("deviceName", capabilities["deviceName"])
    options.set_capability("automationName", capabilities.get("automationName", "UiAutomator2"))

    if "app" in capabilities:
        options.set_capability("app", capabilities["app"])

    if "appPackage" in capabilities:
        options.set_capability("appPackage", capabilities["appPackage"])

    if "appActivity" in capabilities:
        options.set_capability("appActivity", capabilities["appActivity"])

    options.set_capability("noReset", capabilities.get("noReset", False))

    return webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options
    )