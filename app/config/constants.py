"""Fixed values used across the app. These only change when the code changes."""

QUESTION_MIN_LENGTH = 3
QUESTION_MAX_LENGTH = 500

HEALTH_STATUS_OK = "ok"

INVALID_REQUEST_MESSAGE = "Invalid request"
INTERNAL_ERROR_MESSAGE = "Internal server error"
NO_PRODUCT_FOUND_MESSAGE = "No supported product found in your question. Try mentioning one, like P1."

SUPPORTED_PRODUCTS = [
    {"code": "P1", "name": "Product 1", "category": "Category A"},
    {"code": "P2", "name": "Product 2", "category": "Category A"},
    {"code": "P3", "name": "Product 3", "category": "Category B"},
]
