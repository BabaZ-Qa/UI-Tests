import pytest
from ddt import ddt, data
import unittest
from Tests_Pages.Homepage import Homepage


@pytest.mark.usefixtures("test_setup")
@ddt
class TestAppShoes(unittest.TestCase):
    items = ["50's Rockabilly Polka Dot Top JR Plus Size", "Blue and green Sneaker", "Blue Jeans", "Casual Golf Belt", "Custom T-Shirt",
             "Denim Short with Rhinestones", "Genuine Leather Handbag with Cell Phone Holder & Many Pockets", "Green and blue Sneaker"]

    @data((items))
    def test_app_shoes(self, expected_message):
        homepage = Homepage(self.driver)
        homepage.click_apparel_shoes()
        message = homepage.verify_apparel_shoes_items()
        assert message == expected_message
