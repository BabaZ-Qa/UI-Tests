test_home_try.py

Overview:

This automated test verifies that a user can add a book to the shopping cart directly from the Books section without opening the product details page. 
The test ensures that the selected product appears correctly in the shopping cart. 
The test uses the Page Object Model (POM) approach for better maintainability.

Test Scenario:

1. Navigate to the homepage.
2. Click on the "Books" section at the top of the page.
3. Add "Fiction books" directly to the cart without viewing its details.
4. Verify that the selected book appears in the shopping cart.

Purpose:

- To validate that products can be added to the cart directly from the listing without opening the details page.
- To ensure the shopping cart accurately reflects user actions.
- Useful for UI validation and regression testing.

Test Details:

- File Name: test_home_try.py
- Section Tested: Homepage → Books("Fiction books")
- Test Type: Functional, UI Validation
- Framework: (Selenium, Pytest)
- Approach: Page Object Model (POM)
- Expected Result: The selected book should appear in the shopping cart.

Notes:

- This test can be extended to other product categories.
- Using POM ensures the test is maintainable and scalable for future updates.