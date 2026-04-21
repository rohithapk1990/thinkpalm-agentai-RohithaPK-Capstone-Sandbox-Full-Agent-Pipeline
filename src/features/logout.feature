Feature: logout

  Scenario: Basic functionality
    Given I am on the SauceDemo application
    When I perform the action related to logout
    Then I should see the expected result

  Scenario: Error handling
    Given I am on the SauceDemo application
    When I perform an invalid action related to logout
    Then I should see an appropriate error message
