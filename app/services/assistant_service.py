"""The main logic of the app. Answers are fixed for now, with no LLM involved."""
import logging

from app.config.constants import NO_PRODUCT_FOUND_MESSAGE, SUPPORTED_PRODUCTS
from app.schemas.models import Product, QueryResponse

logger = logging.getLogger(__name__)


class AssistantService:
    """Handles product listing and user questions."""

    def get_products(self) -> list[Product]:
        """Return all supported products."""
        products = []
        for item in SUPPORTED_PRODUCTS:
            products.append(
                Product(code=item["code"], name=item["name"], category=item["category"])
            )
        return products

    def answer_query(self, question: str) -> QueryResponse:
        """Check which product codes appear in the question and reply."""
        question_lower = question.lower()
        matched = []
        for item in SUPPORTED_PRODUCTS:
            if item["code"].lower() in question_lower:
                matched.append(item["name"])

        if matched:
            answer = f"Your question is about: {', '.join(matched)}."
        else:
            answer = NO_PRODUCT_FOUND_MESSAGE

        logger.info("Query answered, matched %d product(s)", len(matched))
        return QueryResponse(question=question, answer=answer, matched_products=matched)


def get_assistant_service() -> AssistantService:
    """FastAPI calls this and passes the service into the endpoints."""
    return AssistantService()