from selene import browser, be, have
from test_fixtures import bad_search_queries, search_queries, wait_for_loading


def test_search_duckduckgo(setting_browser, search_queries, open_base_url, wait_for_loading):

   browser.element('[name="q"]').should(be.blank).type(search_queries['query']).press_enter()

   browser.element('[data-testid="result-title-a"]').should(have.text(search_queries['expected_result']))


def test_bad_search_duckduckgo(setting_browser, open_base_url, bad_search_queries, wait_for_loading):

   browser.element('[name="q"]').should(be.blank).type(bad_search_queries['query']).press_enter()

   browser.element('[data-testid="mainline"]').element('./*[contains(text(), "' + bad_search_queries['expected_result'] + '")]')
