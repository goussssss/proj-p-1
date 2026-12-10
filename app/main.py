"""Starting point of the app."""
from fastapi import FastAPI

from app.api.routes import router
from app.config import get_settings
from app.errors import register_exception_handlers
from app.logging_config import setup_logging

settings = get_settings()
setup_logging(settings.log_level)

app = FastAPI(title=settings.app_name, version=settings.app_version)
register_exception_handlers(app)
app.include_router(router)
