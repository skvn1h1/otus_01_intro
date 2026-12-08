import pytest

BASE_URL = 'https://dog.ceo/api'


def test_list_all_breeds_returns_success(api_session):
    response = api_session.get(f'{BASE_URL}/breeds/list/all')

    assert response.status_code == 200
    payload = response.json()
    assert payload['status'] == 'success'
    assert isinstance(payload['message'], dict)
    assert payload['message']


def test_random_image_returns_image_url(api_session):
    response = api_session.get(f'{BASE_URL}/breeds/image/random')

    assert response.status_code == 200
    payload = response.json()
    assert payload['status'] == 'success'
    assert payload['message'].startswith('https://images.dog.ceo/breeds/')


@pytest.mark.parametrize('count', [1, 3, 5])
def test_random_images_returns_requested_count(api_session, count):
    response = api_session.get(f'{BASE_URL}/breeds/image/random/{count}')

    assert response.status_code == 200
    payload = response.json()
    assert payload['status'] == 'success'
    assert len(payload['message']) == count
    assert all(
        image.startswith('https://images.dog.ceo/breeds/')
        for image in payload['message']
    )


@pytest.mark.parametrize('breed', ['hound', 'bulldog', 'husky'])
def test_breed_images_belong_to_requested_breed(api_session, breed):
    response = api_session.get(f'{BASE_URL}/breed/{breed}/images')

    assert response.status_code == 200
    payload = response.json()
    assert payload['status'] == 'success'
    assert payload['message']
    assert all(f'/breeds/{breed}' in image for image in payload['message'])


def test_sub_breeds_list_contains_known_hound_sub_breeds(api_session):
    response = api_session.get(f'{BASE_URL}/breed/hound/list')

    assert response.status_code == 200
    payload = response.json()
    assert payload['status'] == 'success'
    assert {'afghan', 'basset', 'blood'} <= set(payload['message'])


def test_unknown_breed_returns_404(api_session):
    response = api_session.get(f'{BASE_URL}/breed/notabreed/images')

    assert response.status_code == 404
    payload = response.json()
    assert payload['status'] == 'error'
    assert payload['code'] == 404
