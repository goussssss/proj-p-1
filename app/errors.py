"""All error handling lives here, so every error response looks the same."""
import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

logger = logging.getLogger(__name__)


async def validation_error_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """Runs when the request body doesn't match the Pydantic model."""
    details = [f"{error['loc'][-1]}: {error['msg']}" for error in exc.errors()]
    logger.warning("Validation failed on %s", request.url.path)
    return JSONResponse(status_code=422, content={"error": "Invalid request", "details": details})


async def unhandled_error_handler(request: Request, exc: Exception) -> JSONResponse:
    """Runs for any unexpected error, so the client never sees internal details."""
    logger.error("Unexpected error on %s", request.url.path, exc_info=exc)
    return JSONResponse(status_code=500, content={"error": "Internal server error"})


def register_exception_handlers(app: FastAPI) -> None:
    """Connect the handlers above to the app."""
    app.add_exception_handler(RequestValidationError, validation_error_handler)
    app.add_exception_handler(Exception, unhandled_error_handler)
