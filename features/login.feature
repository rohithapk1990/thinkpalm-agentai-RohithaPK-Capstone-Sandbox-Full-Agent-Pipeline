Feature: SauceDemo Login Functionality

  Scenario: Successful login with valid credentials
    Given I am on the SauceDemo login page
    When I enter username "standard_user" in the username field
    And I enter password "secret_sauce" in the password field
    And I click the login button
    Then I should be redirected to the inventory page
    And I should see the products header

  Scenario: Failed login with invalid credentials
    Given I am on the SauceDemo login page
    When I enter username "invalid_user" in the username field
    And I enter password "wrong_password" in the password field
    And I click the login button
    Then I should see an error message "Epic sadface: Username and password do not match any user in this service"
    And I should remain on the login page

  Scenario: Login with locked out user
    Given I am on the SauceDemo login page
    When I enter username "locked_out_user" in the username field
    And I enter password "secret_sauce" in the password field
    And I click the login button
    Then I should see error message "Epic sadface: Sorry, this user has been locked out"
    And I should remain on the login page

  Scenario: Login with empty credentials
    Given I am on the SauceDemo login page
    When I leave the username field empty
    And I leave the password field empty
    And I click the login button
    Then I should see error message "Epic sadface: Username is required"
    And I should remain on the login page
