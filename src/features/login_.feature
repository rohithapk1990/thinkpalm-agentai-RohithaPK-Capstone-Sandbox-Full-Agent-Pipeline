```gherkin
Feature: Login Functionality

  Background:
    Given I navigate to the SauceDemo e-commerce application

  Scenario: Successful login with standard user
    Given I am on the login page
    When I enter valid standard user credentials
    And I click the login button
    Then I should be redirected to the product inventory page

  Scenario: Unsuccessful login with locked out user
    Given I am on the login page
    When I enter locked out user credentials
    And I click the login button
    Then I should see an error message indicating user is locked out

  Scenario: Unsuccessful login with problem user
    Given I am on the login page
    When I enter problem user credentials
    And I click the login button
    Then I should see an error message indicating issues with user account

  Scenario: Edge case - Login with invalid username
    Given I am on the login page
    When I enter an invalid username
    And I enter a valid password
    And I click the login button
    Then I should see an error message indicating invalid username

  Scenario: Edge case - Login with invalid password
    Given I am on the login page
    When I enter a valid username
    And I enter an invalid password
    And I click the login button
    Then I should see an error message indicating invalid password

  Scenario Outline: Boundary test with different user types
    Given I am on the login page
    When I enter "<username>" and "<password>"
    And I click the login button
    Then I should "<result>"

    Examples:
      | username        | password        | result                            |
      | standard_user   | secret_sauce    | be redirected to the product page  |
      | locked_out_user | secret_sauce    | see an error message               |
      | problem_user    | secret_sauce    | see an error message               |
      | invalid_user    | invalid_pass    | see an error message               |
```