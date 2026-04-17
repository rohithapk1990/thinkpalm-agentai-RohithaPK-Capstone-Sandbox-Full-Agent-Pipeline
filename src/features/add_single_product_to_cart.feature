```gherkin
Feature: Add single product to cart

  Scenario: Add a product to the cart successfully as a standard user
    Given I am on the SauceDemo login page
    When I log in as a standard_user with username "standard_user" and password "secret_sauce"
    And I navigate to the product inventory page
    And I add the product "Sauce Labs Backpack" to the cart
    Then the product "Sauce Labs Backpack" should be displayed in the shopping cart

  Scenario: Attempt to add a product to the cart as a locked out user
    Given I am on the SauceDemo login page
    When I log in as a locked_out_user with username "locked_out_user" and password "secret_sauce"
    And I navigate to the product inventory page
    And I attempt to add the product "Sauce Labs Backpack" to the cart
    Then I should see an error message indicating the user is locked out

  Scenario: Add a product to the cart with quantity limit
    Given I am on the SauceDemo login page
    When I log in as a problem_user with username "problem_user" and password "secret_sauce"
    And I navigate to the product inventory page
    And I add the product "Sauce Labs Bike Light" with a quantity of 5 to the cart
    Then the product "Sauce Labs Bike Light" with quantity 5 should be displayed in the shopping cart

  Scenario: Attempt to add a non-existing product to the cart
    Given I am on the SauceDemo login page
    When I log in as a standard_user with username "standard_user" and password "secret_sauce"
    And I navigate to the product inventory page
    And I attempt to add a non-existing product "Invalid Product" to the cart
    Then I should see an error message indicating the product is not found

  Scenario: Add a product to the cart with maximum quantity
    Given I am on the SauceDemo login page
    When I log in as a standard_user with username "standard_user" and password "secret_sauce"
    And I navigate to the product inventory page
    And I add the product "Sauce Labs Bolt T-Shirt" with a quantity of 10 to the cart
    Then the product "Sauce Labs Bolt T-Shirt" with quantity 10 should be displayed in the shopping cart
```