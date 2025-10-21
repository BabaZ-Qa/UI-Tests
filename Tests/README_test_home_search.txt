test_home_search.py

Overview:

This automated test verifies the search functionality on the homepage by checking the visibility of products returned when searching for "diamond". 
The test uses both Data-Driven Testing (DDT) and the Page Object Model (POM) approach for better maintainability and scalability.

Test Scenario:

1. Navigate to the homepage.
2. Enter the keyword "diamond" in the search box.
3. Perform the search.
4. Verify that the products related to "diamond" are displayed and visible to the user.

Purpose:

- To validate that the search functionality works correctly on the homepage.
- To ensure that relevant products appear and are visible after a search.
- Useful for UI validation and regression testing.

Test Details:

- File Name: test_home_search.py
- Search Keyword: "diamond"
- Test Type: Functional, UI Validation
- Framework: (Selenium, Pytest)
- Approach: Data-Driven Testing (DDT) and Page Object Model (POM)
- Expected Result: All products related to "diamond" are displayed correctly on the search results page.

Notes:

- The test can be extended to validate different search keywords using DDT.
- Using POM ensures that the test is maintainable and scalable for future updates.