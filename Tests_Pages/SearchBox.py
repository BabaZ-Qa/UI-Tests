from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from Tests_Pages.PageBase import PageBase


class Searchpage(PageBase):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    SEARCH_BOX = (By.ID, "small-searchterms")
    MESSAGE_AFTER_SEARCH = (By.XPATH, "//strong[@class='warning']")

    def enter_text_in_search_box(self, kelime):
        button = self.driver.find_element(*Searchpage.SEARCH_BOX)
        button.send_keys(kelime)
        button.send_keys(Keys.ENTER)
        self.wait_element_visibility(Searchpage.MESSAGE_AFTER_SEARCH)

    def verify_correct_message_is_displayed(self):
        message = self.driver.find_element(
            *Searchpage.MESSAGE_AFTER_SEARCH).text
        return message
