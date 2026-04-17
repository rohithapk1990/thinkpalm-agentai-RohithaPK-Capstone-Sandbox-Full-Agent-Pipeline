```gherkin
Feature: Remove single product from cart

  Background:
    Given I am on the SauceDemo login page

  Scenario: Standard user removes a single product from the cart
    Given I log in as a standard user
    When I add a product to the cart
    And I navigate to the shopping cart
    When I remove the product from the cart
    Then the product should be removed successfully

  Scenario: Locked out user tries to remove a product from the cart
    Given I log in as a locked out user
    When I try to remove a product from the cart
    Then I should see an error message indicating inability to remove product

  Scenario: Problem user removes the only product from the cart
    Given I log in as a problem user
    And I have only one product in the cart
    When I remove the product from the cart
    Then the cart should be empty

  Scenario: Standard user tries to remove a non-existing product from the cart
    Given I log in as a standard user
    And the cart is empty
    When I try to remove a non-existing product from the cart
    Then I should see a message indicating the product is not found

  Scenario: Standard user removes multiple products from the cart
    Given I log in as a standard user
    And I have multiple products in the cart
    When I remove all products from the cart
    Then the cart should be empty

  Scenario: Standard user removes a product while checking out
    Given I log in as a standard user
    And I have a product in the cart
    When I proceed to checkout
    And I go back to the cart to remove the product
    Then the product should be successfully removed from the cart

```