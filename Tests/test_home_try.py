import pytest
from Tests_Pages.Homepage import Homepage


@pytest.mark.usefixtures("test_setup")
class TestHomeTry:

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.homepage = Homepage(self.driver)

    def test_click_add_to_cart_from_books_section(self):
        urun_page = self.homepage.click_books_link()
        urun_page.add_to_cart_without_clicking_product()

        message = urun_page.verify_product_added_to_cart()
        assert message == "The product has been added to your shopping cart"
