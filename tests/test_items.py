from fastapi.testclient import TestClient

from app.database import store
from app.main import app

client = TestClient(app)


def test_create_and_list_items() -> None:
    store.items.clear()
    store.next_id = 1

    create_response = client.post(
        "/api/v1/items",
        json={"name": "Prototype Item", "description": "A sample item", "price": 49.99},
    )

    assert create_response.status_code == 201
    created = create_response.json()
    assert created["name"] == "Prototype Item"
    assert created["price"] == 49.99

    list_response = client.get("/api/v1/items")
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1


def test_update_item() -> None:
    store.items.clear()
    store.next_id = 1
    client.post(
        "/api/v1/items",
        json={"name": "Original", "description": "Initial", "price": 10.0},
    )

    update_response = client.put(
        "/api/v1/items/1",
        json={"name": "Updated Name", "price": 25.5},
    )

    assert update_response.status_code == 200
    body = update_response.json()
    assert body["name"] == "Updated Name"
    assert body["price"] == 25.5


def test_delete_item() -> None:
    store.items.clear()
    store.next_id = 1
    client.post("/api/v1/items", json={"name": "Delete Me", "price": 7.5})

    response = client.delete("/api/v1/items/1")
    assert response.status_code == 204

    fetch_response = client.get("/api/v1/items/1")
    assert fetch_response.status_code == 404
