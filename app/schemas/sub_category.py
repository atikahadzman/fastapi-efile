from pydantic import BaseModel, ConfigDict
from app.schemas.pagination import PaginatedResponse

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

SubCategoryPaginationResponse = PaginatedResponse[SubCategoryResponse]