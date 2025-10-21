import pytest
from Tests_Pages.Homepage import Homepage


@pytest.mark.usefixtures("test_setup")
class TestBooksAddCart:

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.homepage = Homepage(self.driver)

    def test_books_add_to_cart(self):
        books_link = self.homepage.click_books_link()

        books_cart_page = books_link.click_fiction_books_item()

        books_cart_page.increase_items_quantity_and_verify()
        books_cart_page.click_add_to_cart_button()

        message = books_cart_page.verify_product_in_cart()
        assert message == "The latest fiction book"
