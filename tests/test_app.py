import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_health_get_returns_200(client):
    response = client.get('/health')
    assert response.status_code == 200

def test_health_get_returns_empty_body(client):
    response = client.get('/health')
    assert response.data == b''

def test_health_post_returns_405(client):
    response = client.post('/health')
    assert response.status_code == 405

def test_invalid_route_returns_404(client):
    response = client.get('/invalid')
    assert response.status_code == 404