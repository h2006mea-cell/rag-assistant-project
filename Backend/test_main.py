from fastapi.testclient import TestClient
from App.main import app

client = TestClient(app)


def test_root():
    r = client.get('/')
    assert r.status_code == 200
    assert r.json() == {'status': 'ok'}
