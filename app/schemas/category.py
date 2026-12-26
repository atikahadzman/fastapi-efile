from pydantic import BaseModel, ConfigDict

class CategoryCreate(BaseModel):
    categoryId: int
    categoryNo: str
    categoryName: str


class CategoryUpdate(BaseModel):
    categoryId: int | None = None
    categoryNo: str | None = None
    categoryName: str | None = None
    

class CategoryResponse(BaseModel):
    categoryId: int
    categoryNo: str
    categoryName: str

    model_config = ConfigDict(from_attributes=True)