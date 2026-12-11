"""GET /health endpoint."""
from fastapi import APIRouter, Depends

from app.config.constants import HEALTH_STATUS_OK
from app.config.settings import Settings, get_settings
from app.schemas.models import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health(settings: Settings = Depends(get_settings)) -> HealthResponse:
    """Check that the app is running."""
    return HealthResponse(
        status=HEALTH_STATUS_OK,
        app_name=settings.app_name,
        version=settings.app_version,
        environment=settings.environment,
    )
