```gherkin
Feature: User should be able to logout

  Scenario: User successfully logs out from the application
    Given User is logged in to the SauceDemo e-commerce application
    When User clicks on the logout button in the menu
    Then User should be logged out and redirected to the login page

  Scenario: User tries to logout without being logged in
    Given User is not logged in to the SauceDemo e-commerce application
    When User tries to click on the logout button in the menu
    Then User should see an error message indicating they are not logged in

  Scenario: User logs out with items in the shopping cart
    Given User is logged in to the SauceDemo e-commerce application
    And User has items in the shopping cart
    When User clicks on the logout button in the menu
    Then User should be prompted to confirm logout with items in the cart
    And User can choose to proceed with logout or cancel

  Scenario: User logs out after removing all items from the shopping cart
    Given User is logged in to the SauceDemo e-commerce application
    And User has added items to the shopping cart
    And User removes all items from the shopping cart
    When User clicks on the logout button in the menu
    Then User should be logged out without any confirmation prompt

  Scenario: User attempts to logout during checkout process
    Given User is logged in to the SauceDemo e-commerce application
    And User is in the middle of the checkout process
    When User tries to click on the logout button in the menu
    Then User should be prevented from logging out and prompted to complete the checkout first
```