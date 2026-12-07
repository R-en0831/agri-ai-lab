from fastapi.testclient import TestClient
from src.api import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Agri AI Lab API is running"
    }


def test_high_risk_prediction():
    response = client.post(
        "/predict",
        json={
            "temperature": 32,
            "humidity": 65,
            "soil_moisture": 25
        }
    )

    assert response.status_code == 200
    assert response.json() == {
        "risk": 1,
        "risk_level": "HIGH"
    }


def test_invalid_input():
    response = client.post(
        "/predict",
        json={
            "temperature": 100,
            "humidity": 65,
            "soil_moisture": 25
        }
    )

    assert response.status_code == 422