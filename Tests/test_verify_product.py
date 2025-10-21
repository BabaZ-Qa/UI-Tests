import pytest
from Tests_Pages.Homepage import Homepage
from ddt import ddt, data
import unittest


@pytest.mark.usefixtures("test_setup")
@ddt
class TestUrunDogru(unittest.TestCase):
    items = ["3rd Album", "Music 2", "Music 2"]

    @data((items))
    def test_verify_items_visibility(self, expected_items):
        arama_sehifesi = Homepage(self.driver)
        arama_sehifesi.click_digital_downloads()
        message = arama_sehifesi.verify_digital_search_results()
        assert message == expected_items
