import pytest

BASE_URL = 'https://api.openbrewerydb.org/v1/breweries'

BREWERY_FIELDS = {'id', 'name', 'brewery_type', 'city', 'state_province', 'country'}


def test_list_returns_breweries_with_expected_fields(api_session):
    response = api_session.get(BASE_URL, params={'per_page': 5})

    assert response.status_code == 200
    breweries = response.json()
    assert len(breweries) == 5
    assert all(BREWERY_FIELDS <= set(brewery) for brewery in breweries)


@pytest.mark.parametrize('per_page', [1, 3, 5])
def test_per_page_limits_result_size(api_session, per_page):
    response = api_session.get(BASE_URL, params={'per_page': per_page})

    assert response.status_code == 200
    assert len(response.json()) == per_page


@pytest.mark.parametrize('state', ['california', 'texas'])
def test_filter_by_state(api_session, state):
    response = api_session.get(
        BASE_URL,
        params={'by_state': state, 'per_page': 3},
    )

    assert response.status_code == 200
    breweries = response.json()
    assert breweries
    assert all(
        (brewery['state_province'] or '').casefold() == state
        for brewery in breweries
    )


def test_get_brewery_by_id_returns_same_brewery(api_session):
    list_response = api_session.get(BASE_URL, params={'per_page': 1})
    brewery = list_response.json()[0]

    response = api_session.get(f'{BASE_URL}/{brewery["id"]}')

    assert response.status_code == 200
    assert response.json()['id'] == brewery['id']
    assert response.json()['name'] == brewery['name']


def test_autocomplete_returns_matching_breweries(api_session):
    response = api_session.get(
        f'{BASE_URL}/autocomplete',
        params={'query': 'dog'},
    )

    assert response.status_code == 200
    breweries = response.json()
    assert breweries
    assert all('dog' in brewery['name'].casefold() for brewery in breweries)


def test_meta_contains_total_and_state_statistics(api_session):
    response = api_session.get(f'{BASE_URL}/meta')

    assert response.status_code == 200
    payload = response.json()
    assert isinstance(payload['total'], int)
    assert payload['total'] > 0
    assert isinstance(payload['by_state'], dict)
    assert payload['by_state']


def test_unknown_brewery_returns_404(api_session):
    response = api_session.get(f'{BASE_URL}/not-an-id')

    assert response.status_code == 404
