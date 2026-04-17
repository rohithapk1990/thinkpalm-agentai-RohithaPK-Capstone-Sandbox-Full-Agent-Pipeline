```gherkin
Feature: Remove multiple products from cart

  Scenario: Remove multiple products from cart successfully
    Given User is logged in as "standard_user"
    And User has added multiple products to the cart
    When User removes the selected products from the cart
    Then The selected products should be successfully removed from the cart
    And The cart should be updated with the remaining products

  Scenario: Attempt to remove products when the cart is empty
    Given User is logged in as "standard_user"
    And The cart is empty
    When User attempts to remove products from the cart
    Then An error message should be displayed indicating the cart is empty

  Scenario: Remove products with invalid quantity
    Given User is logged in as "standard_user"
    And User has added multiple products to the cart
    When User attempts to remove products with an invalid quantity
    Then An error message should be displayed indicating an invalid quantity

  Scenario: Remove products with special characters in quantity
    Given User is logged in as "standard_user"
    And User has added multiple products to the cart
    When User attempts to remove products with special characters in the quantity
    Then An error message should be displayed indicating special characters are not allowed in quantity

  Scenario: Verify cart after removing all products
    Given User is logged in as "standard_user"
    And User has added multiple products to the cart
    When User removes all products from the cart
    Then The cart should be empty

  Scenario: Attempt to remove products with a different user type
    Given User is logged in as "locked_out_user"
    And User has added multiple products to the cart
    When User attempts to remove products from the cart
    Then An error message should be displayed indicating permission denied

```