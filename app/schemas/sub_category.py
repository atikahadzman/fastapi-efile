from pydantic import BaseModel, ConfigDict

class SubCategoryCreate(BaseModel):
    subid: int
    subName: str
    categoryId: int


class SubCategoryUpdate(BaseModel):
    subName: str | None = None
    categoryId: int | None = None
    

class SubCategoryResponse(BaseModel):
    subid: int
    subName: str
    categoryId: int

    model_config = ConfigDict(from_attributes=True)