import sys
from pathlib import Path

import pytest
import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'src'))

API_TIMEOUT = 30


def pytest_addoption(parser):
    parser.addoption(
        '--url',
        action='store',
        default='https://ya.ru',
        help='URL to check (default: https://ya.ru)',
    )
    parser.addoption(
        '--status_code',
        action='store',
        type=int,
        default=200,
        help='Expected HTTP status code (default: 200)',
    )


class ApiSession(requests.Session):
    def request(self, method, url, **kwargs):
        kwargs.setdefault('timeout', API_TIMEOUT)
        return super().request(method, url, **kwargs)


@pytest.fixture(scope='session')
def api_session():
    with ApiSession() as session:
        session.headers.update(
            {
                'Accept': 'application/json',
                'User-Agent': 'otus-api-tests/1.0',
            }
        )
        yield session
