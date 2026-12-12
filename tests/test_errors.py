"""Tests for the centralized error handlers in app/errors.py."""
from fastapi.testclient import TestClient

from app.main import app
from app.services.assistant_service import get_assistant_service

# raise_server_exceptions=False lets us see the 500 response instead of the test crashing
client = TestClient(app, raise_server_exceptions=False)


class BrokenService:
    """A fake service that always fails, so we can trigger an unexpected error."""

    def answer_query(self, _question):
        """Pretend something went wrong inside the service."""
        raise RuntimeError("something broke")


def test_validation_error_shows_field_name():
    response = client.post("/query", json={})
    body = response.json()
    assert response.status_code == 422
    assert body["error"] == "Invalid request"
    assert body["details"][0].startswith("question")


def test_question_with_wrong_type_is_rejected():
    response = client.post("/query", json={"question": 123})
    assert response.status_code == 422
    assert response.json()["error"] == "Invalid request"


def test_question_too_long_is_rejected():
    response = client.post("/query", json={"question": "a" * 501})
    assert response.status_code == 422


def test_unexpected_error_returns_500():
    app.dependency_overrides[get_assistant_service] = BrokenService
    try:
        response = client.post("/query", json={"question": "MX40 issue"})
    finally:
        app.dependency_overrides.clear()
    assert response.status_code == 500
    assert response.json() == {"error": "Internal server error"}
    