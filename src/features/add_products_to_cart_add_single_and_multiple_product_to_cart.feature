Feature: Add products to cart

Add single and multiple product to cart

  Scenario: Basic functionality
    Given I am on the SauceDemo application
    When I perform the action related to Add products to cart

Add single and multiple product to cart
    Then I should see the expected result

  Scenario: Error handling
    Given I am on the SauceDemo application
    When I perform an invalid action related to Add products to cart

Add single and multiple product to cart
    Then I should see an appropriate error message
