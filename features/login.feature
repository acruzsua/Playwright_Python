Feature: SauceDemo login
  As a user
  I want to log in to SauceDemo
  So that I can access the inventory

  @smoke
  Scenario: valid login
    Given the user is on the SauceDemo login page
    When the user logs in with valid credentials
    Then the inventory page should be displayed

  @smoke
  Scenario: invalid login
    Given the user is on the SauceDemo login page
    When the user logs in with invalid credentials
    Then the login error message should be displayed
