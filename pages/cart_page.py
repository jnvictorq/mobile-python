class CartPage:

    def __init__(self, driver):
        self.driver = driver

    def get_title(self):
        return self.driver.find_element("accessibility id", "container header").text