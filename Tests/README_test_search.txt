test_search.py

Overview:

This automated test verifies the validation message displayed when the user enters fewer than three characters in the homepage search box.  
It ensures that the system correctly enforces the minimum search term length rule.  
The test is implemented using both Data-Driven Testing (DDT) and the Page Object Model (POM) for better structure.

Test Scenario:

1. Navigate to the homepage.
2. Enter “ab” into the search box.
3. Verify that the following message is displayed:
   - "Search term minimum length is 3 characters."

Purpose:

- To validate that the search functionality properly restricts short search terms.  
- To ensure the system provides clear feedback messages to users.  
- Useful for negative testing and input validation scenarios.

Test Details:

- File Name: test_search.py  
- Input Value: “ab”  
- Expected Message: "Search term minimum length is 3 characters."  
- Test Type: Negative Test, Functional Test  
- Framework: (Selenium, Pytest)  
- Approach: Data-Driven Testing (DDT) and Page Object Model (POM)  
- Expected Result: The system should display the validation message for short search terms.

Notes:

- This test can be extended to verify different invalid or valid input lengths.  
- Using DDT allows easy expansion for multiple input scenarios, and POM ensures maintainability.