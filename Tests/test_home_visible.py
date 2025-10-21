import pytest
from Tests_Pages.GiftCardHomepage import GiftCardHome


@pytest.mark.usefixtures("test_setup")
class TestTopSections:
    def test_verify_top_sections_are_visible(self):
        items = ["BOOKS", "COMPUTERS", "ELECTRONICS",
                 "APPAREL & SHOES", "DIGITAL DOWNLOADS", "JEWELRY", "GIFT CARDS"]
        homepage = GiftCardHome(self.driver)
        message = homepage.top_sections()
        assert items == message
