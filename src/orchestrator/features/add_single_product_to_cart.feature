```gherkin
Feature: Add single product to cart

  Scenario: Standard user adds a product to cart successfully
    Given User is logged in as a standard_user
    And User is on the product inventory page
    When User adds a product to the cart
    Then The product should be successfully added to the cart

  Scenario: Locked out user tries to add a product to cart
    Given User is logged in as a locked_out_user
    And User is on the product inventory page
    When User tries to add a product to the cart
    Then An error message indicating locked out status should be displayed

  Scenario: Problem user adds a product to cart with insufficient stock
    Given User is logged in as a problem_user
    And User is on the product inventory page
    And There is only one item left in stock
    When User tries to add the last item to the cart
    Then An error message indicating insufficient stock should be displayed

  Scenario: Standard user adds multiple identical products to cart
    Given User is logged in as a standard_user
    And User is on the product inventory page
    When User adds the same product multiple times to the cart
    Then The cart should display the correct quantity of the product

  Scenario: Standard user adds a product to cart and removes it
    Given User is logged in as a standard_user
    And User is on the product inventory page
    When User adds a product to the cart
    And User removes the product from the cart
    Then The cart should be empty

  Scenario: Standard user adds a product to cart with maximum quantity
    Given User is logged in as a standard_user
    And User is on the product inventory page
    And The maximum quantity of the product is in stock
    When User adds the maximum quantity of the product to the cart
    Then The cart should display the maximum quantity of the product

```