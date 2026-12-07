import pytest

BASE_URL = 'https://jsonplaceholder.typicode.com'

POST_FIELDS = {'userId', 'id', 'title', 'body'}


def test_get_posts_returns_all_posts(api_session):
    response = api_session.get(f'{BASE_URL}/posts')

    assert response.status_code == 200
    posts = response.json()
    assert len(posts) == 100
    assert all(POST_FIELDS <= set(post) for post in posts)


@pytest.mark.parametrize('post_id', [1, 10, 50, 100])
def test_get_post_by_id(api_session, post_id):
    response = api_session.get(f'{BASE_URL}/posts/{post_id}')

    assert response.status_code == 200
    post = response.json()
    assert post['id'] == post_id
    assert POST_FIELDS <= set(post)
    assert isinstance(post['title'], str)
    assert post['title']


@pytest.mark.parametrize(
    'resource',
    ['posts', 'comments', 'albums', 'photos', 'todos', 'users'],
)
def test_resource_collections_are_available(api_session, resource):
    response = api_session.get(f'{BASE_URL}/{resource}')

    assert response.status_code == 200
    items = response.json()
    assert isinstance(items, list)
    assert items
    assert all('id' in item for item in items)


def test_comments_for_post_belong_to_that_post(api_session):
    response = api_session.get(f'{BASE_URL}/posts/1/comments')

    assert response.status_code == 200
    comments = response.json()
    assert comments
    assert all(comment['postId'] == 1 for comment in comments)


@pytest.mark.parametrize('post_id', [1, 2, 3])
def test_filter_comments_by_post_id(api_session, post_id):
    response = api_session.get(
        f'{BASE_URL}/comments',
        params={'postId': post_id},
    )

    assert response.status_code == 200
    comments = response.json()
    assert comments
    assert all(comment['postId'] == post_id for comment in comments)


def test_create_post_returns_created_resource(api_session):
    new_post = {
        'title': 'OTUS homework',
        'body': 'API testing with pytest',
        'userId': 1,
    }

    response = api_session.post(f'{BASE_URL}/posts', json=new_post)

    assert response.status_code == 201
    created_post = response.json()
    assert created_post['title'] == new_post['title']
    assert created_post['body'] == new_post['body']
    assert created_post['userId'] == new_post['userId']
    assert 'id' in created_post


def test_update_post_changes_title(api_session):
    response = api_session.patch(
        f'{BASE_URL}/posts/1',
        json={'title': 'Updated title'},
    )

    assert response.status_code == 200
    assert response.json()['title'] == 'Updated title'


def test_delete_post_returns_empty_object(api_session):
    response = api_session.delete(f'{BASE_URL}/posts/1')

    assert response.status_code == 200
    assert response.json() == {}


def test_get_unknown_post_returns_404(api_session):
    response = api_session.get(f'{BASE_URL}/posts/999999')

    assert response.status_code == 404
