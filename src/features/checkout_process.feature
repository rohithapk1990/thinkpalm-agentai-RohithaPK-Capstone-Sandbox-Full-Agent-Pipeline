```gherkin
Feature: Checkout process for SauceDemo e-commerce application

  Scenario: Standard user successfully completes checkout process
    Given I am logged in as a standard user
    When I add a product to the cart
    And I proceed to checkout
    Then I should see the order confirmation page

  Scenario: Locked out user attempts to checkout
    Given I am logged in as a locked out user
    When I try to add a product to the cart
    Then I should see an error message indicating account lockout

  Scenario: Problem user encounters an issue during checkout
    Given I am logged in as a problem user
    And my cart has an item added
    When I proceed to checkout with incorrect shipping address
    Then I should see an error message to correct the address

  Scenario: User removes an item from the shopping cart
    Given I am logged in as a standard user
    And I have added multiple items to the cart
    When I remove an item from the cart
    Then I should see the updated cart without the removed item

  Scenario: User attempts to checkout with an empty cart
    Given I am logged in as a standard user
    And my shopping cart is empty
    When I proceed to checkout
    Then I should see a message indicating the empty cart

  Scenario: User exceeds the maximum quantity for a product in the cart
    Given I am logged in as a standard user
    And I have added the maximum quantity of a product to the cart
    When I try to increase the quantity of that product
    Then I should see a message indicating the maximum quantity reached
```