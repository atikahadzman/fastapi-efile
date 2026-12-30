from pydantic import BaseModel, ConfigDict
from typing import List

class SubCategoryCreate(BaseModel):
    subName: str
    categoryId: int


class SubCategoryUpdate(BaseModel):
    subName: str | None = None
    categoryId: int | None = None
    

class SubCategoryResponse(BaseModel):
    subid: int
    subName: str | None = None
    categoryId: int | None = None
    categoryCode: str | None = None
    categoryName: str | None = None

    model_config = ConfigDict(from_attributes=True)

class PaginationResponse(BaseModel):
    current_page: int
    page_size: int
    total_records: int
    total_pages: int
    has_next: bool
    has_previous: bool

class SubCategoryPaginationResponse(BaseModel):
    data: List[SubCategoryResponse]
    pagination: PaginationResponse