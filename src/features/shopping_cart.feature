Feature: SauceDemo Shopping Cart Management

  Scenario: Add multiple products to cart
    Given I am logged in as "standard_user"
    And I am on the inventory page
    When I add "Sauce Labs Backpack" to cart
    And I add "Sauce Labs Bike Light" to cart
    And I add "Sauce Labs Bolt T-Shirt" to cart
    Then the cart badge should show "3"
    And the cart icon should be visible

  Scenario: Remove single product from cart
    Given I have multiple products in my cart
    And I am on the cart page
    When I remove "Sauce Labs Bike Light" from cart
    Then the cart should contain 2 products
    And "Sauce Labs Bike Light" should not be visible in cart

  Scenario: Remove all products from cart
    Given I have products in my cart
    And I am on the cart page
    When I remove all products from cart
    Then the cart badge should not be visible
    And the cart should be empty

  Scenario: Navigate to cart with items
    Given I have added products to cart
    When I click the cart icon
    Then I should be redirected to the cart page
    And I should see the added products in cart

  Scenario: Add product then remove immediately
    Given I am on the inventory page
    When I add "Sauce Labs Backpack" to cart
    And I immediately remove "Sauce Labs Backpack" from cart
    Then the cart should be empty
    And the cart badge should not be visible
