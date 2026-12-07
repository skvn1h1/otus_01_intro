import pytest
import requests

TIMEOUT = 30


@pytest.fixture(scope='session')
def url(request):
    return request.config.getoption('--url')


@pytest.fixture(scope='session')
def status_code(request):
    return request.config.getoption('--status_code')


def test_url_returns_expected_status_code(url, status_code):
    response = requests.get(
        url,
        timeout=TIMEOUT,
        headers={'User-Agent': 'otus-api-tests/1.0'},
    )

    assert response.status_code == status_code
