import pytest
from Tests_Pages.Homepage import Homepage
from ddt import ddt, data, unpack
import unittest


@pytest.mark.usefixtures("test_setup")
@ddt
class TestArananUrun(unittest.TestCase):
    items = ["Black & White Diamond Heart", "Diamond Pave Earrings",
             "Diamond Tennis Bracelet", "Vintage Style Three Stone Diamond Engagement Ring"]

    @data(("diamond", items))
    @unpack
    def verify_products(self, items_name, expected_result):
        homepage = Homepage(self.driver)
        homepage.enter_text_in_search_box(items_name)
        actual_result = homepage.verify_correct_product_is_displayed()
        assert expected_result == actual_result
