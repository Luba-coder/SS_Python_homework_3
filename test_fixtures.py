import time

import pytest
from selene import browser

@pytest.fixture
def search_queries():
    return {
        'query': 'yashaka/selene',
        'expected_result': 'Selene - GitHub Pages'
    }

@pytest.fixture
def bad_search_queries():
    search_term = 'кефбывошщгйкцвсч'
    return {
        'query': search_term,
        'expected_result': f'По запросу {search_term} ничего не найдено.'
    }

@pytest.fixture
def wait_for_loading():
    """Ждет загрузки страницы"""
    time.sleep(2)