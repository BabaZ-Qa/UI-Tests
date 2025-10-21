test_home_visible.py

Overview:

This automated test verifies the visibility of the top navigation sections on the homepage. 
The test ensures that all main categories are displayed correctly to the user. 
The test uses the Page Object Model (POM) approach for maintainability and readability.

Test Scenario:

1. Navigate to the homepage.
2. Verify that the following top sections are visible:
   - BOOKS
   - COMPUTERS
   - ELECTRONICS
   - APPAREL & SHOES
   - DIGITAL DOWNLOADS
   - JEWELRY
   - GIFT CARDS

Purpose:

- To validate that all main homepage navigation sections are displayed correctly.
- To ensure a proper user interface and navigation experience.
- Useful for UI validation and regression testing.

Test Details:

- File Name: test_home_visible.py
- Sections Tested: Homepage top navigation
- Test Type: UI Validation, Functional Test
- Framework: (Selenium, Pytest)
- Approach: Page Object Model (POM)
- Expected Result: All top navigation sections should be visible and displayed correctly.

Notes:

- This test can be extended to verify click functionality of each top section.
- Using POM ensures the test is maintainable and scalable for future updates.