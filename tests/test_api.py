from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_health_endpoint_does_not_expose_secrets():
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert "OPENAI_API_KEY" not in body


def test_homepage_is_served():
    response = client.get("/")
    assert response.status_code == 200
    assert "Nytherix AI" in response.text


def test_chat_requires_server_side_api_key(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    response = client.post("/api/chat", json={"message": "Hello", "history": []})
    assert response.status_code == 503
