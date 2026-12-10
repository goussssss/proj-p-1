"""The API endpoints. They pass the work to the service layer."""
from fastapi import APIRouter, Depends

from app.config import Settings, get_settings
from app.schemas.models import HealthResponse, ProductListResponse, QueryRequest, QueryResponse
from app.services.assistant_service import AssistantService

router = APIRouter()


def get_assistant_service() -> AssistantService:
    """FastAPI calls this and passes the service into the endpoints."""
    return AssistantService()


@router.get("/health", response_model=HealthResponse)
def health(settings: Settings = Depends(get_settings)) -> HealthResponse:
    """Check that the app is running."""
    return HealthResponse(
        status="ok",
        app_name=settings.app_name,
        version=settings.app_version,
        environment=settings.environment,
    )


@router.get("/products", response_model=ProductListResponse)
def list_products(
    service: AssistantService = Depends(get_assistant_service),
) -> ProductListResponse:
    """Return the list of supported products."""
    products = service.get_products()
    return ProductListResponse(count=len(products), products=products)


@router.post("/query", response_model=QueryResponse)
def query(
    payload: QueryRequest,
    service: AssistantService = Depends(get_assistant_service),
) -> QueryResponse:
    """Answer the user's question."""
    return service.answer_query(payload.question)
