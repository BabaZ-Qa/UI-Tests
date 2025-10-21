from selenium.webdriver.common.by import By
from Tests_Pages.GiftCardPrice import GiftCardPrice

from Tests_Pages.PageBase import PageBase


class GiftCardHome(PageBase):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    GIFT_CARD_PRODUCT_CLICK = (
        By.XPATH, "//h2/a[text()='$25 Virtual Gift Card']")
    TOP_SECTIONS = (By.XPATH, "//ul[@class='top-menu']/li/a")

    def click_gift_item(self):
        gift_product_link = self.wait_element_visibility(
            GiftCardHome.GIFT_CARD_PRODUCT_CLICK)
        gift_product_link.click()
        gift_price = GiftCardPrice(self.driver)
        return gift_price

    def top_sections(self):
        names = [name.text for name in self.driver.find_elements(
            *GiftCardHome.TOP_SECTIONS)]
        return names
