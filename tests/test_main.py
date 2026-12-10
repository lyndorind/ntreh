from fastapi.testclient import TestClient

from rest_service.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json().get("status") == "ok"


def test_get_items():
    response = client.get("/items")
    assert response.status_code == 200
    assert "items" in response.json()


def test_get_item_not_found():
    response = client.get("/items/999")
    assert response.status_code == 200
    assert response.json() == {"error": "Item not found"}
