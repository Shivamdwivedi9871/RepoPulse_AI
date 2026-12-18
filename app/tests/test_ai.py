from fastapi.testclient import TestClient
from unittest.mock import patch
from app.main import app

client = TestClient(app)

def test_rag_sync():
    response = client.post('/ai/sync')
    assert response.status_code==200

def test_rag_ask():
    with patch('app.ai.routes.ask_question', return_value='New Issue found'):
        answer = client.post('/ai/ask', json={'question':'Any issue'})
        assert answer.status_code == 200