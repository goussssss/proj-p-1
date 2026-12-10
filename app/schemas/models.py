"""Pydantic models that define what the API accepts and returns."""
from pydantic import BaseModel, ConfigDict, Field


class HealthResponse(BaseModel):
    """What GET /health returns."""

    status: str
    app_name: str
    version: str
    environment: str


class Product(BaseModel):
    """One Philips patient monitoring product."""

    code: str
    name: str
    category: str


class ProductListResponse(BaseModel):
    """What GET /products returns."""

    count: int
    products: list[Product]


class QueryRequest(BaseModel):
    """What POST /query expects in the request body."""

    # removes extra spaces, so "   " counts as empty and gets rejected
    model_config = ConfigDict(str_strip_whitespace=True)

    question: str = Field(min_length=3, max_length=500)


class QueryResponse(BaseModel):
    """What POST /query returns."""

    question: str
    answer: str
    matched_products: list[str]
