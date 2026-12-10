"""Tests that call the API endpoints."""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_products_returns_list():
    response = client.get("/products")
    body = response.json()
    assert response.status_code == 200
    assert body["count"] == len(body["products"])


def test_query_with_known_product():
    response = client.post("/query", json={"question": "MX40 keeps losing connection"})
    assert response.status_code == 200
    assert response.json()["matched_products"] == ["IntelliVue MX40"]


def test_query_without_known_product():
    response = client.post("/query", json={"question": "Why is the monitor beeping?"})
    assert response.status_code == 200
    assert response.json()["matched_products"] == []


def test_query_blank_question_is_rejected():
    response = client.post("/query", json={"question": "    "})
    assert response.status_code == 422
    assert response.json()["error"] == "Invalid request"


def test_query_missing_question_is_rejected():
    response = client.post("/query", json={})
    assert response.status_code == 422
