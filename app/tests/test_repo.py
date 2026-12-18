from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_repo():
    response = client.post('/repo/create', json={'owner':'tiangolo', 'repo_name':'fastapi'})

    assert response.status_code in (200, 400)
    res = response.json()
    print(res)

def test_get_repo():
    response = client.get('/repo')
    assert response.status_code == 200