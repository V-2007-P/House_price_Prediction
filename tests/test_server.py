import pytest
from server import app

@pytest.fixture
def client():
    return app.test_client()

def test_health_endpoint(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json() == {'status': 'ok'}
    assert response.headers.get('Access-Control-Allow-Origin') == '*'
