```gherkin
Feature: Logout functionality

  Scenario: User successfully logs out
    Given User is logged in to SauceDemo application
    When User clicks on the Logout button
    Then User is redirected to the login page
    And User should see the login form

  Scenario: User logs out while on the product inventory page
    Given User is logged in to SauceDemo application
    And User is on the product inventory page
    When User clicks on the Logout button
    Then User is redirected to the login page

  Scenario: User tries to access functionalities after logging out
    Given User is logged in to SauceDemo application
    When User clicks on the Logout button
    And User tries to add a product to the cart
    Then User should be prompted to log in again

  Scenario: User logs out multiple times consecutively
    Given User is logged in to SauceDemo application
    When User logs out
    And User logs out again
    Then User should still be on the login page

  Scenario: User tries to log out without being logged in
    Given User is not logged in to SauceDemo application
    When User tries to log out
    Then User should see a message indicating to log in first

  Scenario: User encounters an error while logging out
    Given User is logged in to SauceDemo application
    When User clicks on the Logout button
    And There is an unexpected error
    Then User should see an error message

```