```gherkin
Feature: Add multiple products to cart

  Scenario: Add multiple products to cart for standard user
    Given I am a standard user logged in to SauceDemo
    When I navigate to the product inventory page
    And I add "Sauce Labs Backpack" to the cart
    And I add "Sauce Labs Bike Light" to the cart
    Then both products should be in the shopping cart
    And the total number of items in the cart should be 2

  Scenario: Add multiple products to cart for locked out user
    Given I am a locked out user logged in to SauceDemo
    When I try to add products to the cart
    Then I should see an error message indicating inability to add products
    And the shopping cart should be empty

  Scenario: Add multiple products to cart with problem user
    Given I am a problem user logged in to SauceDemo
    When I add a product to the cart
    And I try to add another product but it fails
    Then the first product should still be in the cart
    And the total number of items in the cart should be 1

  Scenario: Add maximum number of products to cart
    Given I am a standard user logged in to SauceDemo
    When I add the maximum allowed quantity of "Sauce Labs Backpack" to the cart
    Then the cart should contain the maximum quantity of the product
    And I should not be able to add more of the same product to the cart

  Scenario: Add products to cart and proceed to checkout
    Given I am a standard user logged in to SauceDemo
    When I add "Sauce Labs Bolt T-Shirt" to the cart
    And I proceed to checkout
    Then the selected product should be in the checkout summary
    And I should be able to complete the checkout process successfully
```