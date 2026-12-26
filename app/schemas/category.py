from pydantic import BaseModel, ConfigDict

class CategoryCreate(BaseModel):
    categoryId: int
    categoryCode: str
    categoryName: str


class CategoryUpdate(BaseModel):
    categoryId: int | None = None
    categoryCode: str | None = None
    categoryName: str | None = None
    

class CategoryResponse(BaseModel):
    categoryId: int
    categoryCode: str
    categoryName: str

    model_config = ConfigDict(from_attributes=True)