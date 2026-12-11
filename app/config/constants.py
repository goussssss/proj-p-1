"""Fixed values used across the app. These only change when the code changes."""

QUESTION_MIN_LENGTH = 3
QUESTION_MAX_LENGTH = 500

HEALTH_STATUS_OK = "ok"

INVALID_REQUEST_MESSAGE = "Invalid request"
INTERNAL_ERROR_MESSAGE = "Internal server error"
NO_PRODUCT_FOUND_MESSAGE = "No supported product found in your question. Try mentioning one, like MX40."

SUPPORTED_PRODUCTS = [
    {"code": "MX40", "name": "IntelliVue MX40", "category": "Wearable patient monitor"},
    {"code": "MX450", "name": "IntelliVue MX450", "category": "Bedside patient monitor"},
    {"code": "MX750", "name": "IntelliVue MX750", "category": "Bedside patient monitor"},
    {"code": "MX850", "name": "IntelliVue MX850", "category": "Bedside patient monitor"},
    {"code": "X3", "name": "IntelliVue X3", "category": "Transport patient monitor"},
]
