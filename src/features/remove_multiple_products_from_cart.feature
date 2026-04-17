```gherkin
Feature: Remove multiple products from cart

  Background:
    Given I am on the SauceDemo e-commerce application login page

  Scenario: Remove multiple products from cart successfully
    Given I log in as a "standard_user"
    And I add "Sauce Labs Backpack" to the cart
    And I add "Sauce Labs Bike Light" to the cart
    When I remove "Sauce Labs Backpack" from the cart
    Then "Sauce Labs Backpack" should be removed from the cart
    And "Sauce Labs Bike Light" should still be in the cart

  Scenario: Attempt to remove a product that is not in the cart
    Given I log in as a "standard_user"
    And I add "Sauce Labs Fleece Jacket" to the cart
    When I try to remove "Sauce Labs Bike Light" from the cart
    Then I should see an error message indicating the product is not in the cart

  Scenario: Remove all products from the cart
    Given I log in as a "standard_user"
    And I add "Sauce Labs Bolt T-Shirt" to the cart
    And I add "Sauce Labs Onesie" to the cart
    When I remove all products from the cart
    Then the cart should be empty

  Scenario: Attempt to remove products when the cart is already empty
    Given I log in as a "standard_user"
    When I attempt to remove a product from an empty cart
    Then I should see a message indicating the cart is already empty

  Scenario: Remove products from cart as a locked out user
    Given I log in as a "locked_out_user"
    And I have products in the cart
    When I try to remove a product from the cart
    Then I should see an error message indicating the user is locked out

  Scenario: Remove products from cart with network issues
    Given I log in as a "standard_user"
    And I have products in the cart
    And the network connection is unstable
    When I attempt to remove a product from the cart
    Then I should see a message indicating network issues preventing product removal
```