import unittest
import pytest
from Tests_Pages.SearchBox import Searchpage
from ddt import ddt, data, unpack


@pytest.mark.usefixtures("test_setup")
@ddt
class TestAramaSehifesi(unittest.TestCase):
    @data(("ab", "Search term minimum length is 3 characters"))
    @unpack
    def test_verify_error_message_for_two_letter_search(self, letter, expected_message):
        search_button = Searchpage(self.driver)
        search_button.enter_text_in_search_box(letter)

        message = search_button.verify_correct_message_is_displayed()
        assert message == expected_message
