```gherkin
Feature: Final logout functionality in SauceDemo e-commerce application

  Scenario: Standard user successfully logs out
    Given User is logged in as a standard user
    When User clicks on the Logout button
    Then User should be successfully logged out and redirected to the login page

  Scenario: Locked out user attempts to logout
    Given User is logged in as a locked out user
    When User attempts to click on the Logout button
    Then User should see an error message indicating inability to logout

  Scenario: Problem user experiences session timeout during logout
    Given User is logged in as a problem user
    And User's session expires
    When User tries to click on the Logout button
    Then User should be prompted to log in again due to session timeout

  Scenario: User logs out from an empty shopping cart
    Given User is logged in
    And User's shopping cart is empty
    When User clicks on the Logout button
    Then User should be successfully logged out and redirected to the login page

  Scenario: User logs out with items in the shopping cart
    Given User is logged in
    And User has items in the shopping cart
    When User clicks on the Logout button
    Then User should be prompted with a confirmation dialog before logging out

  Scenario: User logs out multiple times consecutively
    Given User is logged in
    When User clicks on the Logout button multiple times
    Then User should be logged out only once and subsequent clicks should have no effect

```