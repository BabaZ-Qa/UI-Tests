test_books_add_cart.py

Overview:

This automated test verifies the "Add to Cart" functionality for Fiction Books in the Books section of the website.
The test uses the Page Object Model (POM) approach for better maintainability and readability.

Test Scenario:

1. Navigate to the "Books" section on the homepage.
2. Select a "Fiction Book" product.
3. Increase the product quantity as needed.
4. Click the "Add to Cart" button.
5. Verify that the selected product appears correctly in the cart with the updated quantity.

Purpose:

- To validate that a user can add "Fiction Books" to the cart with a specified quantity.
- To ensure the cart accurately reflects user actions.
- Useful for UI validation and functional regression testing.

Test Details:

- File Name: test_books_add_cart.py
- Section Tested: Books("Fiction Books")
- Test Type: Functional, UI Validation
- Framework: (Selenium, Pytest)
- Approach: Page Object Model (POM)
- Expected Result: The selected Fiction Book should appear in the cart with the correct quantity.

Notes:

- The test can be extended for other book categories or products.
- Using POM ensures the test is scalable and easy to maintain.