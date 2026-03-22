# features/homepage.feature
# ─────────────────────────────────────────────────────────────
# CUCUMBER BDD — Behaviour Driven Development
#
# WHY BDD / Gherkin syntax?
# Business stakeholders (Product Owners, Business Analysts, clients)
# cannot read Python code. But they CAN read:
#   Given I am on the homepage
#   When I click the Mystery category
#   Then I should see a list of mystery books
#
# This becomes the CONTRACT between QA and the business.
# The business writes/approves the scenarios. QA automates them.
# When a scenario fails, the business understands WHY without
# needing a developer to translate the error.
#
# FORMAT:
#   Feature: describes the feature being tested
#   Scenario: one specific test case
#   Given: precondition / setup state
#   When:  the action the user takes
#   Then:  the expected outcome
#   And:   continuation of Given/When/Then
# ─────────────────────────────────────────────────────────────

Feature: Books to Scrape Homepage

  As a book browsing user
  I want to navigate the homepage and browse by category
  So that I can find books I am interested in

  Background:
    Given I am on the Books to Scrape homepage

  Scenario: Homepage loads with books
    Then the page title should contain "Books to Scrape"
    And I should see at least 1 book on the page

  Scenario: Homepage shows exactly 20 books per page
    Then exactly 20 books should be displayed

  Scenario: Navigate to Mystery category
    When I click on the "Mystery" category
    Then the page URL should contain "mystery"
    And I should see at least 1 book on the page

  Scenario: Navigate to Romance category
    When I click on the "Romance" category
    Then the page URL should contain "romance"
    And I should see at least 1 book on the page

  Scenario Outline: Multiple categories load correctly
    When I click on the "<category>" category
    Then the page URL should contain "<url_fragment>"
    And I should see at least 1 book on the page

    Examples:
      | category   | url_fragment |
      | Mystery    | mystery      |
      | Romance    | romance      |
      | Classics   | classics     |

  Scenario: Navigate to next page
    When I click the next page button
    Then the page URL should contain "page-2"
    And exactly 20 books should be displayed
