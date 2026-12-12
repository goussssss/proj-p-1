"""Tests for the service layer on its own, without calling the API."""
from app.services.assistant_service import AssistantService

service = AssistantService()


def test_get_products_is_not_empty():
    assert len(service.get_products()) > 0

def test_answer_query_finds_two_products():
    result = service.answer_query("Compare P1 and P2")
    assert result.matched_products == ["Product 1", "Product 2"]
