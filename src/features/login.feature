```gherkin
Feature: Login to SauceDemo e-commerce application

  Background:
    Given I open the SauceDemo e-commerce application

  Scenario: Login with standard_user credentials
    Given I am on the login page
    When I enter username "standard_user" and password "secret_sauce"
    And I click the login button
    Then I should be logged in successfully

  Scenario: Login with locked_out_user credentials
    Given I am on the login page
    When I enter username "locked_out_user" and password "secret_sauce"
    And I click the login button
    Then I should see an error message for locked out user

  Scenario: Login with invalid credentials
    Given I am on the login page
    When I enter invalid username "invalid_user" and password "invalid_password"
    And I click the login button
    Then I should see an error message for invalid credentials

  Scenario: Login with problem_user credentials
    Given I am on the login page
    When I enter username "problem_user" and password "secret_sauce"
    And I click the login button
    Then I should be logged in successfully

  Scenario: Login with empty username and password
    Given I am on the login page
    When I leave both username and password fields empty
    And I click the login button
    Then I should see an error message for missing credentials

  Scenario: Login with special characters in credentials
    Given I am on the login page
    When I enter username "user@123" and password "password!@#"
    And I click the login button
    Then I should see an error message for invalid characters in credentials
```