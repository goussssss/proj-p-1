"""Sets up logging so every log line is printed as JSON."""
import json
import logging
from datetime import datetime, timezone


class JsonFormatter(logging.Formatter):
    """Turns a log record into a JSON string."""

    def format(self, record: logging.LogRecord) -> str:
        log_entry = {
            "time": datetime.fromtimestamp(record.created, tz=timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        if record.exc_info:
            log_entry["error"] = self.formatException(record.exc_info)
        return json.dumps(log_entry)


def setup_logging(level: str) -> None:
    """Set up the parent logger app. All child loggers app. use it"""
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())

    parent_logger = logging.getLogger("app")
    parent_logger.handlers = [handler]
    parent_logger.setLevel(level.upper())
    parent_logger.propagate = False


def get_logger(name: str) -> logging.Logger:
    """Give a file its own logger. Names starting with "app." are children of the parent"""
    return logging.getLogger(name)
