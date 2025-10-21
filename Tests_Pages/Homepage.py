from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from Tests_Pages.PageBase import PageBase
from Tests_Pages.Laptop_cart_page import LaptopCartpage


class Homepage(PageBase):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    LAPTOP_ITEM = ((
        By.XPATH, "//h2/a[text()='14.1-inch Laptop']"))
    SEARCH_BOX = (By.ID, "small-searchterms")
    DIAMOND_ITEMS = (By.XPATH, "//div[@class='product-item']//h2/a")
    DIGITAL_DOWNLOADS = (By.XPATH, "//a[contains(text(),'Digital downloads')]")
    DIGITAL_DOWNLOADS_ITEMS = (By.CSS_SELECTOR, "div h2 a")
    APPAREL_SHOES = (By.XPATH, "//li/a[contains(text(),'Apparel & Shoes')]")
    APPAREL_SHOES_ITEMS = (By.CSS_SELECTOR, "h2.product-title a")

    BOOKS_LINK = (
        By.XPATH, "//li[@class='inactive']/a[contains(text(),'Books')]")

    def click_laptop_product(self):
        self.driver.find_element(*Homepage.LAPTOP_ITEM).click()
        laptop_page = LaptopCartpage(self.driver)
        return laptop_page

    def click_books_link(self):
        self.driver.find_element(*Homepage.BOOKS_LINK).click()
        click_books_item = LaptopCartpage(self.driver)
        return click_books_item

    def click_books_link(self):
        self.driver.find_element(
            By.XPATH, "//li/a[contains(text(),'Books')]").click()
        items_page = LaptopCartpage(self.driver)
        return items_page

    def enter_text_in_search_box(self, aranan):
        self.wait_element_presence(Homepage.SEARCH_BOX)
        search = self.driver.find_element(
            *Homepage.SEARCH_BOX)
        search.send_keys(aranan)
        search.send_keys(Keys.ENTER)
        self.wait_element_visibility(Homepage.DIAMOND_ITEMS)

    def verify_correct_product_is_displayed(self):
        searched_products = [item.text for item in self.driver.find_elements(
            *Homepage.DIAMOND_ITEMS)]
        return searched_products

    def click_digital_downloads(self):
        self.driver.find_element(*Homepage.DIGITAL_DOWNLOADS).click()
        self.wait_element_visibility(Homepage.DIGITAL_DOWNLOADS_ITEMS)

    def verify_digital_search_results(self):
        items = [item.text for item in self.driver.find_elements(
            *Homepage.DIGITAL_DOWNLOADS_ITEMS)]
        return items

    def click_apparel_shoes(self):
        self.driver.find_element(*Homepage.APPAREL_SHOES).click()
        self.wait_element_visibility(Homepage.APPAREL_SHOES_ITEMS)

    def verify_apparel_shoes_items(self):
        items = [item.text for item in self.driver.find_elements(
            *Homepage.APPAREL_SHOES_ITEMS)]
        return items
