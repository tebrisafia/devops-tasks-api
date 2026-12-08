from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_list_tasks():
    create_res = client.post("/tasks", json={"title": "Apprendre Docker"})
    assert create_res.status_code == 201
    assert create_res.json()["title"] == "Apprendre Docker"

    list_res = client.get("/tasks")
    assert list_res.status_code == 200
    assert any(t["title"] == "Apprendre Docker" for t in list_res.json())