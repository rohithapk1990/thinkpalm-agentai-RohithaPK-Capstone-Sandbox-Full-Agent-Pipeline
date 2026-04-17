```gherkin
Feature: logout

  Scenario: Successful logout for standard user
    Given User is logged in with username "standard_user" and password "secret123"
    When User clicks on the Logout button
    Then User should be redirected to the login page

  Scenario: Unsuccessful logout for locked out user
    Given User is logged in with username "locked_out_user" and password "locked456"
    When User attempts to logout
    Then User should see an error message "Cannot logout due to account being locked"

  Scenario: Logout while on the checkout process
    Given User is logged in with username "problem_user" and password "problem789"
    And User has items in the shopping cart
    When User proceeds to checkout without completing the process
    And User clicks on the Logout button
    Then User should be redirected to the login page

  Scenario: Logout with empty shopping cart
    Given User is logged in with username "standard_user" and password "secret123"
    And User has an empty shopping cart
    When User clicks on the Logout button
    Then User should be redirected to the login page

  Scenario: Logout with network interruption
    Given User is logged in with username "standard_user" and password "secret123"
    And User has items in the shopping cart
    And Network connection is lost
    When User clicks on the Logout button
    Then User should see a message "Failed to logout. Please try again later"

  Scenario: Logout after session timeout
    Given User is logged in with username "standard_user" and password "secret123"
    And User's session has timed out
    When User clicks on the Logout button
    Then User should be redirected to the login page
```