"""Fixed values used across the app. These only change when the code changes."""
from pathlib import Path
QUESTION_MIN_LENGTH = 3
QUESTION_MAX_LENGTH = 500

HEALTH_STATUS_OK = "ok"

INVALID_REQUEST_MESSAGE = "Invalid request"
INTERNAL_ERROR_MESSAGE = "Internal server error"
NO_PRODUCT_FOUND_MESSAGE = "No supported product found in your question. Try mentioning one, like P1."

PRODUCTS_CSV_PATH = Path(__file__).resolve().parents[2] / "data" / "products.csv"
