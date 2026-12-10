"""Tests for the service layer on its own, without calling the API."""
from app.services.assistant_service import AssistantService

service = AssistantService()


def test_get_products_is_not_empty():
    assert len(service.get_products()) > 0


def test_answer_query_finds_two_products():
    result = service.answer_query("Compare MX450 and MX750")
    assert result.matched_products == ["IntelliVue MX450", "IntelliVue MX750"]
