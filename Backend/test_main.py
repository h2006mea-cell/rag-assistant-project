from fastapi.testclient import TestClient
from App.main import app

client = TestClient(app)


def test_root():
    r = client.get('/')
    assert r.status_code == 200
    assert r.json() == {'status': 'ok'}


def test_health():
    r = client.get('/health')
    assert r.status_code == 200
    assert r.json() == {'status': 'ok'}


def test_query_invalid_input():
    r = client.post('/query', json={})
    assert r.status_code == 422
