Feature: SauceDemo Logout Functionality

  Scenario: Successful logout from inventory page
    Given I am logged in as "standard_user"
    And I am on the inventory page
    When I click the menu button
    And I click the logout link
    Then I should be redirected to the login page
    And the session should be terminated

  Scenario: Successful logout from cart page
    Given I am logged in as "standard_user"
    And I have products in cart
    And I am on the cart page
    When I click the menu button
    And I click the logout link
    Then I should be redirected to the login page
    And the session should be terminated

  Scenario: Session persistence after logout
    Given I was previously logged in
    And I have logged out
    When I try to access the inventory page directly
    Then I should be redirected to the login page
    And I should see the login form

  Scenario: Complete shopping flow with logout
    Given I am logged in as "standard_user"
    When I add 2 products to cart
    And I navigate to cart
    And I remove 1 product from cart
    And I click the menu button
    And I click the logout link
    Then I should be redirected to the login page
    And the session should be terminated
