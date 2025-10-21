test_items_price_name.py

Overview:

This automated test verifies the correctness of the product name and price for the “$25 Virtual Gift Card” item on the homepage.  
The test ensures that when the user clicks on the product, its details page displays the correct product name and price.  
The Page Object Model (POM) design pattern is used for better maintainability and clarity.

Test Scenario:

1. Navigate to the homepage.
2. Click on the product titled “$25 Virtual Gift Card”.
3. Verify that the product name and price displayed on the product details page are correct.

Purpose:

- To validate that the product information (name and price) is displayed accurately.  
- To ensure data consistency between the homepage and the product details page.  
- Useful for UI and functional validation testing.

Test Details:

- File Name: test_items_price_name.py  
- Product Tested: $25 Virtual Gift Card  
- Test Type: Functional, UI Validation  
- Framework: (Selenium, Pytest)  
- Approach: Page Object Model (POM)  
- Expected Result: The product name and price should match the expected values.

Notes:

- This test can be extended to validate other product details such as description or availability.  
- Using POM improves code readability.