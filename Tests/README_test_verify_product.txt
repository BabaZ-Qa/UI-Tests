test_verify_product.py

Overview:

This automated test verifies the correctness of the products displayed under the “Digital Downloads” section.  
The test ensures that when the user navigates to the Digital Downloads page, all displayed products match the expected search results.  
The Page Object Model (POM) approach is used for better code organization.

Test Scenario:

1. Navigate to the homepage.  
2. Click on the "Digital Downloads" section at the top navigation menu.  
3. Verify that all displayed products in this section are correct.  

Purpose:

- To validate that the Digital Downloads section displays accurate and relevant products.  
- To ensure correct data rendering on the homepage and category page.  
- Useful for UI and functional validation testing.

Test Details:

- File Name: test_verify_product.py  
- Section Tested: Digital Downloads  
- Test Type: Functional, UI Validation  
- Framework: (Selenium, Pytest)  
- Approach: Page Object Model (POM) and Data-Driven Testing (DDT)  
- Expected Result: All displayed products under Digital Downloads should be correct and visible.

Notes:

- This test can be extended to validate product details such as price, name, or availability.  
- Using POM improves test structure, readability.