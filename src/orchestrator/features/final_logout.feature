```gherkin
Feature: Final logout functionality for SauceDemo e-commerce application

  Scenario: Successful logout for standard user
    Given User is logged in as "standard_user"
    When User clicks on the logout button
    Then User should be successfully logged out

  Scenario: Unsuccessful logout for locked out user
    Given User is logged in as "locked_out_user"
    When User attempts to logout
    Then User should see an error message "Unable to logout, account is locked"

  Scenario: Logout with items in the shopping cart
    Given User is logged in as "standard_user"
    And User has added items to the shopping cart
    When User clicks on the logout button
    Then User should be prompted with a confirmation message to remove items from the cart before logging out

  Scenario: Logout while in the checkout process
    Given User is logged in as "standard_user"
    And User is in the middle of the checkout process
    When User clicks on the logout button
    Then User should be prompted with a confirmation message to complete or cancel the checkout before logging out

  Scenario: Attempting to logout without being logged in
    Given User is not logged in
    When User tries to logout
    Then User should see an error message "No user logged in, unable to logout"

  Scenario: Continuous logout attempts after successful logout
    Given User is logged in as "standard_user"
    When User clicks on the logout button
    And User again clicks on the logout button
    Then User should see an error message "Already logged out, unable to logout again"

```