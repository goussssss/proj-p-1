"""GET /products endpoint."""
from fastapi import APIRouter, Depends

from app.schemas.models import ProductListResponse
from app.services.assistant_service import AssistantService, get_assistant_service

router = APIRouter()


@router.get("/products", response_model=ProductListResponse)
def list_products(
    service: AssistantService = Depends(get_assistant_service),
) -> ProductListResponse:
    """Return the list of supported products."""
    products = service.get_products()
    return ProductListResponse(count=len(products), products=products)
