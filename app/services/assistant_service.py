"""The main logic of the app. Answers are fixed for now, with no LLM involved."""
from app.config.logg_config import get_logger
import csv
from app.config.constants import NO_PRODUCT_FOUND_MESSAGE, PRODUCTS_CSV_PATH
from app.schemas.models import Product, QueryResponse

logger = get_logger(__name__)


def load_products() -> list[Product]:
    """Read the products from the CSV file."""
    products = []
    with open(PRODUCTS_CSV_PATH, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            products.append(
                Product(code=row["code"], name=row["name"], category=row["category"])
            )
    logger.info("/products loaded successfully from the CSV")
    return products


class AssistantService:
    """Handles product listing and user questions."""

    def __init__(self) -> None:
        self.products = load_products()

    def get_products(self) -> list[Product]:
        """Return all supported products."""
        logger.info("/products exectued and you recieved the all the products list")
        return self.products

    def answer_query(self, question: str) -> QueryResponse:
        """Check which product codes appear in the question and reply."""
        question_lower = question.lower()
        matched = []
        for product in self.products:
            if product.code.lower() in question_lower:
                matched.append(product.name)

        if matched:
            answer = f"Your question is about: {', '.join(matched)}."
        else:
            answer = NO_PRODUCT_FOUND_MESSAGE

        logger.info("Query answered, matched %d product(s)", len(matched))
        return QueryResponse(question=question, answer=answer, matched_products=matched)


def get_assistant_service() -> AssistantService:
    """FastAPI calls this and passes the service into the endpoints."""
    return AssistantService()
