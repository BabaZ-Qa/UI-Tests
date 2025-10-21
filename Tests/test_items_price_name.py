import pytest
from Tests_Pages.GiftCardHomepage import GiftCardHome
import softest


@pytest.mark.usefixtures("test_setup")
class Testvisible(softest.TestCase):

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.gift_card = GiftCardHome(self.driver)

    @pytest.mark.smut
    def test_verify_items_name_and_price(self):
        gift_item = self.gift_card.click_gift_item()
        gift_name = gift_item.verify_items_name()
        gift_price = gift_item.verify_items_price()

        assert gift_name == '$25 Virtual Gift Card'
        assert gift_price == '25.00'
