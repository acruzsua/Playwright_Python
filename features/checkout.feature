Feature: SauceDemo checkout
  As a buyer
  I want to complete the purchase flow
  So that I can confirm my order

  @smoke
  Scenario: complete checkout successfully
    Given the user is on the SauceDemo login page
    When the user logs in with valid credentials
    And the user sorts the inventory by index 2 and expects "lohi"
    And the user adds "onesie" to the cart
    And the user opens the cart
    And the user proceeds to checkout
    And the user fills buyer information with first name "Alan", last name "Pratt", and postal code "1234"
    And the user continues checkout
    Then the invoice total should be displayed
    When the user finishes the order
    Then the order success message should be displayed
