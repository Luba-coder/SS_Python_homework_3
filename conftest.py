import pytest
from selene import browser

@pytest.fixture(scope="function", autouse=True)
def setting_browser():
        browser.config.window_height = 1080
        browser.config.window_width = 1920
        browser.config.timeout = 10
        print("Настройки браузера выполнены")
        yield
        browser.quit()
        print("Выход")

@pytest.fixture
def open_base_url():
    browser.open('https://duckduckgo.com')
    print("Браузер открыт")

