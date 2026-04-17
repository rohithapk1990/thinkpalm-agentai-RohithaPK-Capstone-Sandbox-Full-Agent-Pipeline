Feature: User should be able to log in

I want to  log into the system

  Scenario: Basic functionality
    Given I am on the SauceDemo application
    When I perform the action related to User should be able to log in

I want to  log into the system
    Then I should see the expected result

  Scenario: Error handling
    Given I am on the SauceDemo application
    When I perform an invalid action related to User should be able to log in

I want to  log into the system
    Then I should see an appropriate error message
