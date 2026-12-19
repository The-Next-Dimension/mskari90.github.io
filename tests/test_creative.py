from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_creative_status_reports_unconfigured_without_exposing_secret(monkeypatch):
    from app.api.v1.routes import creative

    monkeypatch.setattr(creative.settings, "openai_api_key", "")
    response = client.get("/api/v1/creative/status")
    assert response.status_code == 200
    assert response.json()["configured"] is False
    assert "api_key" not in response.json()


def test_generate_requires_backend_key(monkeypatch):
    from app.api.v1.routes import creative

    monkeypatch.setattr(creative.settings, "openai_api_key", "")
    response = client.post(
        "/api/v1/creative/generate",
        json={"mode": "lyrics", "idea": "A story about rebuilding after a hard year"},
    )
    assert response.status_code == 503
    assert "OPENAI_API_KEY" in response.json()["detail"]


def test_generate_rejects_too_short_brief():
    response = client.post(
        "/api/v1/creative/generate",
        json={"mode": "lyrics", "idea": "x"},
    )
    assert response.status_code == 422
