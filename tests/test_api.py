from pathlib import Path

import joblib
import pytest
from fastapi.testclient import TestClient
from sklearn.ensemble import RandomForestRegressor

from app.main import create_app


@pytest.fixture
def client():
    with TestClient(create_app(Path("models"))) as test_client:
        yield test_client


@pytest.mark.parametrize(
    "payload",
    [
        {"model": "fe", "r": -0.01, "g": 1, "b": 2},
        {"model": "fe", "r": 255.01, "g": 1, "b": 2},
        {"model": "fe", "r": 180.925, "g": 1, "b": 2},
        {"model": "fe", "r": "not-a-number", "g": 1, "b": 2},
        {"model": "fe", "r": "NaN", "g": 1, "b": 2},
        {"model": "fe", "r": 1, "g": 1},
    ],
)
def test_predict_rejects_invalid_input(client, payload):
    response = client.post("/api/predict", json=payload)

    assert response.status_code == 422


def test_predict_returns_value_for_valid_input(client):
    response = client.post(
        "/api/predict",
        json={"model": "fe", "r": 180.92, "g": 85, "b": 200.5},
    )

    assert response.status_code == 200
    assert response.json()["model"] == "fe"
    assert isinstance(response.json()["value"], float)


def test_predict_unknown_model_returns_404(client):
    response = client.post(
        "/api/predict",
        json={"model": "unknown", "r": 1, "g": 2, "b": 3},
    )

    assert response.status_code == 404


def test_predict_unavailable_model_returns_409(tmp_path):
    joblib.dump(RandomForestRegressor(), tmp_path / "unfitted.joblib")

    with TestClient(create_app(tmp_path)) as test_client:
        response = test_client.post(
            "/api/predict",
            json={"model": "unfitted", "r": 1, "g": 2, "b": 3},
        )
        page = test_client.get("/")

    assert response.status_code == 409
    assert "unavailable:" in page.text
    assert "not fitted" in page.text


@pytest.mark.parametrize("model", ["fe", "pb"])
def test_prediction_is_deterministic(client, model):
    payload = {"model": model, "r": 180.92, "g": 85, "b": 200.5}

    first = client.post("/api/predict", json=payload)
    second = client.post("/api/predict", json=payload)

    assert first.json()["value"] == second.json()["value"]


def test_models_and_health_routes(client):
    models = client.get("/api/models")
    health = client.get("/healthz")

    assert models.status_code == 200
    assert {model["key"] for model in models.json()} == {"fe", "pb"}
    assert health.json() == {"status": "ok", "models_available": 2}


def test_html_page_and_prediction(client):
    page = client.get("/")
    response = client.post(
        "/predict",
        data={"model": "fe", "r": "180.92", "g": "85", "b": "200.50"},
    )

    assert page.status_code == 200
    assert "Iron (Fe)" in page.text
    assert "/static/img/logo.png" in page.text
    assert "/static/img/unpad-badge.svg" in page.text
    assert "/static/img/unpad-farmasi.webp" in page.text
    assert response.status_code == 200
    assert "ppm" in response.text


def test_image_assets_are_served(client):
    for path in (
        "/static/img/favicon.png",
        "/static/img/logo.png",
        "/static/img/unpad-badge.svg",
        "/static/img/unpad-farmasi.webp",
    ):
        assert client.get(path).status_code == 200


def test_html_prediction_shows_validation_error(client):
    response = client.post(
        "/predict",
        data={"model": "fe", "r": "180.925", "g": "85", "b": "200"},
    )

    assert response.status_code == 200
    assert "ERROR:" in response.text

