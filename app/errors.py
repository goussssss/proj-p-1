"""All error handling lives here, so every error response looks the same."""
from app.config.logg_config import get_logger

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.config.constants import INTERNAL_ERROR_MESSAGE, INVALID_REQUEST_MESSAGE

logger = get_logger(__name__)


async def validation_error_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """Runs when the request data is wrong, like an empty or missing question."""
    details = []
    for error in exc.errors():
        field = error["loc"][-1]
        message = error["msg"]
        details.append(f"{field}: {message}")

    logger.warning("Bad request on %s", request.url.path)
    return JSONResponse(
        status_code=422,
        content={"error": INVALID_REQUEST_MESSAGE, "details": details},
    )


async def unhandled_error_handler(request: Request, exc: Exception) -> JSONResponse:
    """Runs when something breaks that we didn't expect."""
    logger.error("Unexpected error on %s", request.url.path, exc_info=exc)
    return JSONResponse(
        status_code=500,
        content={"error": INTERNAL_ERROR_MESSAGE},
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Tell the app which function handles which error."""
    app.add_exception_handler(RequestValidationError, validation_error_handler)
    app.add_exception_handler(Exception, unhandled_error_handler)
