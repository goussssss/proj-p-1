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
    """Print all logs to the terminal using the JSON format."""
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())

    root_logger = logging.getLogger()
    root_logger.handlers = [handler]
    root_logger.setLevel(level.upper())
