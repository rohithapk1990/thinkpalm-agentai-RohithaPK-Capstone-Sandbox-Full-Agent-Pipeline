```gherkin
Feature: Login to SauceDemo e-commerce application

  Background:
    Given I open the SauceDemo e-commerce application

  Scenario: Login with standard user credentials
    Given I am on the login page
    When I log in with valid standard_user credentials
    Then I should be logged in successfully

  Scenario: Login with locked out user credentials
    Given I am on the login page
    When I log in with locked_out_user credentials
    Then I should see an error message stating "Epic sadface: Sorry, this user has been locked out."

  Scenario: Login with problem user credentials
    Given I am on the login page
    When I log in with problem_user credentials
    Then I should see an error message stating "Epic sadface: Username and password do not match any user in this service"

  Scenario: Login with invalid username
    Given I am on the login page
    When I log in with an invalid username
    Then I should see an error message stating "Epic sadface: Username is required"

  Scenario: Login with invalid password
    Given I am on the login page
    When I log in with an invalid password
    Then I should see an error message stating "Epic sadface: Password is required"

  Scenario: Login when both username and password are invalid
    Given I am on the login page
    When I log in with invalid username and password
    Then I should see an error message stating "Epic sadface: Username and password do not match any user in this service"

  Scenario: Login with empty username and password fields
    Given I am on the login page
    When I log in with empty username and password fields
    Then I should see an error message stating "Epic sadface: Username is required"

  Scenario: Login with whitespace in username and password
    Given I am on the login page
    When I log in with whitespace in username and password
    Then I should see an error message stating "Epic sadface: Username and password do not match any user in this service"

  Scenario: Logout from the application
    Given I am logged in to the application
    When I log out
    Then I should be redirected to the login page
```