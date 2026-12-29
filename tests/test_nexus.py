from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_nexus_status_is_public():
    response = client.get("/api/v1/nexus/status")
    assert response.status_code == 200
    assert response.json()["system"] == "NEXUS"

def test_task_submission_requires_configured_key(monkeypatch, tmp_path):
    from app.api.v1.routes import nexus
    from app.nexus import service
    monkeypatch.setattr(nexus.settings, "nexus_api_key", "test-secret")
    monkeypatch.setattr(service.settings, "nexus_db_path", str(tmp_path / "tasks.db"))
    response = client.post(
        "/api/v1/nexus/tasks",
        headers={"X-NEXUS-Key": "test-secret"},
        json={"task": "Write a rap song with a memorable hook"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["department"] == "music"
    assert data["status"] == "queued"
    assert "No autonomous agent execution" in data["execution_note"]

def test_task_submission_rejects_bad_key(monkeypatch):
    from app.api.v1.routes import nexus
    monkeypatch.setattr(nexus.settings, "nexus_api_key", "correct-secret")
    response = client.post(
        "/api/v1/nexus/tasks",
        headers={"X-NEXUS-Key": "wrong"},
        json={"task": "Review the software API"},
    )
    assert response.status_code == 401

def test_task_submission_rejects_short_task():
    response = client.post(
        "/api/v1/nexus/tasks",
        headers={"X-NEXUS-Key": "anything"},
        json={"task": "x"},
    )
    assert response.status_code == 422
