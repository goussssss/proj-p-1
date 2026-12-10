"""The main logic of the app. Answers are fixed for now, with no LLM involved."""
import logging

from app.schemas.models import Product, QueryResponse

logger = logging.getLogger(__name__)

SUPPORTED_PRODUCTS = [
    Product(code="MX40", name="IntelliVue MX40", category="Wearable patient monitor"),
    Product(code="MX450", name="IntelliVue MX450", category="Bedside patient monitor"),
    Product(code="MX750", name="IntelliVue MX750", category="Bedside patient monitor"),
    Product(code="MX850", name="IntelliVue MX850", category="Bedside patient monitor"),
    Product(code="X3", name="IntelliVue X3", category="Transport patient monitor"),
]


class AssistantService:
    """Handles product listing and user questions."""

    def get_products(self) -> list[Product]:
        """Return all supported products."""
        return SUPPORTED_PRODUCTS

    def answer_query(self, question: str) -> QueryResponse:
        """Check which product codes appear in the question and reply."""
        question_lower = question.lower()
        matched = []
        for product in SUPPORTED_PRODUCTS:
            if product.code.lower() in question_lower:
                matched.append(product.name)

        if matched:
            answer = f"Your question is about: {', '.join(matched)}."
        else:
            answer = "No supported product found in your question. Try mentioning one, like MX40."

        logger.info("Query answered, matched %d product(s)", len(matched))
        return QueryResponse(question=question, answer=answer, matched_products=matched)
