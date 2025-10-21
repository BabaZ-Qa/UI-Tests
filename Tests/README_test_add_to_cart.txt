test_add_to_cart.py

Overview:

This automated test verifies the "Add to Cart" functionality for the Laptop product on the demo e-commerce website. 
It ensures that a user can successfully add a laptop("14.1-inch Laptop") to the cart and confirms that the product appears correctly in the cart.

Test Scenario:

1. Navigate to the home page.
2. Click on the product("14.1-inch Laptop").
3. Click the "Add to Cart" button for the selected Laptop.
4. Verify that the Laptop is successfully added to the cart.
5. Assert that the cart displays the correct product.

Purpose:

- To validate the core functionality of adding a product to the cart.
- To ensure the cart accurately reflects user actions.
- Useful for regression testing and UI validation in e-commerce platforms.

Test Details:
- File Name: test_add_to_cart.py
- Product Tested: Laptop("14.1-inch Laptop")
- Test Type: Functional, UI Validation
- Framework: (Selenium, Pytest)
- Approach: Page Object Model(POM)
- Expected Result: The Cart should display the correct product.


Notes:

- This test can be reused or extended for other products.
- Can be integrated into a continuous integration (CI) pipeline for automated regression testing.