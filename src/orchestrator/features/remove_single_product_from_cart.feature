```gherkin
Feature: Remove single product from cart

  Scenario: Remove a single product from the cart successfully
    Given User is logged in as "standard_user"
    And User has added "Sauce Labs Backpack" to the cart
    When User removes "Sauce Labs Backpack" from the cart
    Then The cart should be empty
    And Cart total should be $0.00

  Scenario: Attempt to remove a product that is not in the cart
    Given User is logged in as "standard_user"
    And User does not have any items in the cart
    When User tries to remove "Sauce Labs Bike Light" from the cart
    Then A message should be displayed stating "Item not found in the cart"

  Scenario: Remove a single product from the cart with multiple items
    Given User is logged in as "standard_user"
    And User has added "Sauce Labs Backpack", "Sauce Labs Bike Light", and "Sauce Labs Bolt T-Shirt" to the cart
    When User removes "Sauce Labs Bolt T-Shirt" from the cart
    Then The cart should contain "Sauce Labs Backpack" and "Sauce Labs Bike Light"
    And Cart total should be updated accordingly

  Scenario: Remove the last product from the cart
    Given User is logged in as "standard_user"
    And User has added "Sauce Labs Bike Light" to the cart
    When User removes "Sauce Labs Bike Light" from the cart
    Then The cart should be empty
    And Cart total should be $0.00

  Scenario: Attempt to remove a product from the cart as a locked out user
    Given User is logged in as "locked_out_user"
    And User has added "Sauce Labs Bike Light" to the cart
    When User tries to remove "Sauce Labs Bike Light" from the cart
    Then A message should be displayed stating "User account is locked"

  Scenario: Attempt to remove a product from the cart as a problem user
    Given User is logged in as "problem_user"
    And User has added "Sauce Labs Backpack" to the cart
    When User tries to remove "Sauce Labs Backpack" from the cart
    Then A message should be displayed stating "An unexpected error occurred, please try again later"

```