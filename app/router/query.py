"""POST /query endpoint."""
from fastapi import APIRouter, Depends

from app.schemas.models import QueryRequest, QueryResponse
from app.services.assistant_service import AssistantService, get_assistant_service

router = APIRouter()


@router.post("/query", response_model=QueryResponse)
def answer_question(
    payload: QueryRequest,
    service: AssistantService = Depends(get_assistant_service),
) -> QueryResponse:
    """Answer the user's question."""
    return service.answer_query(payload.question)
