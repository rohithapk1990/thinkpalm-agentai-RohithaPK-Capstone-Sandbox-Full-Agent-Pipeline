```gherkin
Feature: Add products to cart

  Scenario: Add single product to cart successfully
    Given User is logged in as "standard_user"
    When User navigates to the product inventory page
    And User adds a product with name "Sauce Labs Backpack" to the cart
    Then The product "Sauce Labs Backpack" is added to the cart successfully

  Scenario: Add multiple products to cart successfully
    Given User is logged in as "problem_user"
    When User navigates to the product inventory page
    And User adds following products to the cart:
      | Product Name            |
      | Sauce Labs Backpack     |
      | Sauce Labs Bolt T-Shirt |
    Then The products are added to the cart successfully

  Scenario: Attempt to add product with locked out user
    Given User is logged in as "locked_out_user"
    When User tries to add a product to the cart
    Then User receives an error message "Epic sadface: Sorry, this user has been locked out."

  Scenario: Attempt to add out-of-stock product
    Given User is logged in as "standard_user"
    And Product "Sauce Labs Onesie" is out of stock
    When User tries to add the out-of-stock product to the cart
    Then User receives a notification "Sauce Labs Onesie is out of stock"

  Scenario: Add maximum quantity of a product to cart
    Given User is logged in as "standard_user"
    When User navigates to the product inventory page
    And User adds maximum quantity of product "Sauce Labs Bike Light" to the cart
    Then The maximum quantity of "Sauce Labs Bike Light" is added to the cart successfully

  Scenario: Add product to cart and proceed to checkout
    Given User is logged in as "standard_user"
    When User navigates to the product inventory page
    And User adds a product with name "Sauce Labs Fleece Jacket" to the cart
    And User proceeds to checkout
    Then User is directed to the checkout process

```