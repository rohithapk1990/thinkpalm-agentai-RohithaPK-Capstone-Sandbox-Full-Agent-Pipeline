```gherkin
Feature: Add multiple products to cart

  Scenario: Add multiple products to cart successfully
    Given User is logged in as "standard_user"
    And User is on the product inventory page
    When User adds "Sauce Labs Backpack" to the cart
    And User adds "Sauce Labs Bike Light" to the cart
    Then Both products should be successfully added to the cart
    And Cart should display correct total items and prices

  Scenario: Add products to cart with different user types
    Given User is logged in as "problem_user"
    And User is on the product inventory page
    When User adds "Sauce Labs Fleece Jacket" to the cart
    Then "problem_user" should receive a warning message
    And Cart should remain empty

  Scenario: Add products to cart with locked out user
    Given User is logged in as "locked_out_user"
    And User is on the product inventory page
    When User tries to add a product to the cart
    Then User should be unable to add any products
    And Cart should remain empty

  Scenario: Add maximum number of products to cart
    Given User is logged in as "standard_user"
    And User is on the product inventory page
    When User adds maximum allowed products to the cart
    Then Cart should display a message indicating maximum items reached
    And Cart should not allow adding more items

  Scenario: Add products to cart with insufficient stock
    Given User is logged in as "standard_user"
    And Product "Sauce Labs Onesie" stock is zero
    And User is on the product inventory page
    When User tries to add "Sauce Labs Onesie" to the cart
    Then User should see an out-of-stock message
    And Cart should remain empty

  Scenario: Add products to cart and proceed to checkout
    Given User is logged in as "standard_user"
    And User is on the product inventory page
    When User adds "Sauce Labs Bolt T-Shirt" to the cart
    And User proceeds to checkout
    Then User should be directed to the checkout process
    And Cart should be emptied after checkout

```