from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from Tests_Pages.PageBase import PageBase
from Tests_Pages.Cartpage import CartPage
from Tests_Pages.GiftCardPrice import GiftCardPrice


class LaptopCartpage(PageBase):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    LAPTOP_ADD_TO_CART_BUTTON = ((
        By.CSS_SELECTOR, "input[id^='add-to-cart']"))
    SHOPPING_CART_CLICK = ((By.XPATH, "//a[text()='shopping cart']"))

    FICTION_BOOKS_IETMS_LINK = (By.XPATH, "//h2/a[text()='Fiction']")

    MESSAGE_AFTER_ADDING_TO_CART = (By.XPATH, "(//div//p)[1]")

    ADD_TO_CART_BUTTON_ON_STORE_PAGE = (
        By.XPATH, "(//div/input[contains(@class,'button-2')])[2]")

    def laptop_click_add_to_cart(self):
        self.driver.find_element(
            *LaptopCartpage.LAPTOP_ADD_TO_CART_BUTTON).click()
        WebDriverWait(self.driver, 20).until(expected_conditions.presence_of_element_located(
            (LaptopCartpage.SHOPPING_CART_CLICK)))

    def click_cart_and_view_product(self):
        self.driver.find_element(*LaptopCartpage.SHOPPING_CART_CLICK).click()
        cartpage = CartPage(self.driver)
        return cartpage

    def click_fiction_books_item(self):
        WebDriverWait(self.driver, 20).until(expected_conditions.presence_of_element_located(
            (LaptopCartpage.FICTION_BOOKS_IETMS_LINK)))
        self.driver.find_element(
            *LaptopCartpage.FICTION_BOOKS_IETMS_LINK).click()
        books_cart_page = GiftCardPrice(self.driver)
        return books_cart_page

    def add_to_cart_without_clicking_product(self):
        self.driver.find_element(
            *LaptopCartpage.ADD_TO_CART_BUTTON_ON_STORE_PAGE).click()
        self.wait_element_visible(
            LaptopCartpage.MESSAGE_AFTER_ADDING_TO_CART)

    def verify_product_added_to_cart(self):
        message = self.driver.find_element(
            *LaptopCartpage.MESSAGE_AFTER_ADDING_TO_CART).text
        return message
