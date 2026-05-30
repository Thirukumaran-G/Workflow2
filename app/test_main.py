from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_create_item():
    response = client.post("/items/1", json={
        "name": "Laptop",
        "price": 999.99,
        "in_stock": True
    })
    assert response.status_code == 201

def test_get_item():
    client.post("/items/2", json={"name": "Phone", "price": 499.99})
    response = client.get("/items/2")
    assert response.status_code == 200
    assert response.json()["name"] == "Phone"

def test_get_item_not_found():
    response = client.get("/items/9999")
    assert response.status_code == 404

def test_delete_item():
    client.post("/items/3", json={"name": "Tablet", "price": 299.99})
    response = client.delete("/items/3")
    assert response.status_code == 200