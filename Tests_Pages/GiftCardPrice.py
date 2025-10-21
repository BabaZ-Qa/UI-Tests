from selenium.webdriver.common.by import By
from Tests_Pages.PageBase import PageBase


class GiftCardPrice(PageBase):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    GIFTCARD_ITEMS_NAME = (
        By.XPATH, "//h1[contains(text(),'$25 Virtual Gift Card')]")
    GIFTCARD_ITEMS_PRICE = (By.XPATH, "//span[contains(text(),'25.00')]")

    ADJUST_BOOKS_PRODUCT_QUANTITY = (
        By.CSS_SELECTOR, "input[id^='addtocart']")

    FICTION_BOOKS_ITEMS_ADD_TO_CART_BUTTON = (
        By.CSS_SELECTOR, "input[id^='add-to-cart']")

    VERIFY_PRODUCT_IS_IN_CART = (By.XPATH, "(//div//p)[1]")

    def verify_items_name(self):
        name = self.driver.find_element(
            *GiftCardPrice.GIFTCARD_ITEMS_NAME).text
        return name

    def verify_items_price(self):
        price = self.driver.find_element(
            *GiftCardPrice.GIFTCARD_ITEMS_PRICE).text
        return price

    def increase_items_quantity_and_verify(self):
        self.driver.find_element(
            *GiftCardPrice.ADJUST_BOOKS_PRODUCT_QUANTITY).clear()
        self.driver.find_element(
            *GiftCardPrice.ADJUST_BOOKS_PRODUCT_QUANTITY).send_keys("2")

    def click_add_to_cart_button(self):
        self.driver.find_element(
            *GiftCardPrice.FICTION_BOOKS_ITEMS_ADD_TO_CART_BUTTON).click()
        self.wait_element_presence(
            GiftCardPrice.VERIFY_PRODUCT_IS_IN_CART)

    def verify_product_in_cart(self):
        message = self.driver.find_element(
            *GiftCardPrice.VERIFY_PRODUCT_IS_IN_CART).text
        return message
