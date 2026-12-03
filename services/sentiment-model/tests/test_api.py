from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_positive_review():
    response = client.post("/predict", json={"text": "Great service and fast delivery"})
    assert response.status_code == 200
    assert response.json()["label"] == "positive"


def test_negative_review():
    response = client.post("/predict", json={"text": "The app keeps crashing and support never replied"})
    assert response.status_code == 200
    assert response.json()["label"] == "negative"


def test_empty_text_is_rejected():
    response = client.post("/predict", json={"text": ""})
    assert response.status_code == 422
