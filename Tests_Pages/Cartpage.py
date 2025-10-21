from selenium.webdriver.common.by import By


class CartPage:
    def __init__(self, driver):
        self.driver = driver

    LAPTOP_PRODUCT_NAME = (By.XPATH, "//td/a[text()='14.1-inch Laptop']")

    def verify_product_in_cart(self):
        message = self.driver.find_element(
            *CartPage.LAPTOP_PRODUCT_NAME).text
        return message
