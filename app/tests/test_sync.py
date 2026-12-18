from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_repo_sync():
    response = client.post('/repo/2/sync_issues')
    if response.status_code == 200:
        assert isinstance(response.json, list)
        response.json()[0]['id']
    
    assert response.status_code in (404, 400)