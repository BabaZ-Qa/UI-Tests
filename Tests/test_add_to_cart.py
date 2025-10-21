import pytest
from Tests_Pages.Homepage import Homepage


@pytest.mark.usefixtures("test_setup")
class TestCartButton:

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.homepage = Homepage(self.driver)

    def test_add_products_to_cart(self):
        self.driver.get("https://demowebshop.tricentis.com/")
        laptop_page = self.homepage.click_laptop_product()
        laptop_page.laptop_click_add_to_cart()
        cartpage = laptop_page.click_cart_and_view_product()
        message = cartpage.verify_product_in_cart()
        assert message == "14.1-inch Laptop"
