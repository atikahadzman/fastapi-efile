from typing import Generic, TypeVar
from pydantic import BaseModel
from typing import List

T = TypeVar("T")

class PaginationResponse(BaseModel):
    current_page: int
    page_size: int
    total_records: int
    total_pages: int
    has_next: bool
    has_previous: bool


class PaginatedResponse(BaseModel, Generic[T]):
    data: list[T]
    pagination: PaginationResponse