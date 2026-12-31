from typing import Union
from pydantic import BaseModel, ConfigDict
from app.schemas.pagination import PaginatedResponse

class LevelCreate(BaseModel):
    # levelid: int
    levelNo: int
    levelDesc: str
    categoryId: int
    cabinetid: int
    subid: int


class LevelUpdate(BaseModel):
    levelNo: int | None = None
    levelDesc: str | None = None
    categoryId: int | None = None
    cabinetid: int | None = None
    subid: int | None = None
    

class LevelResponse(BaseModel):
    levelid: int
    levelNo: Union[int, str]
    levelDesc: Union[str, int]
    categoryId: int | None = None
    categoryCode: str | None = None
    categoryName: str | None = None
    subid: int | None = None
    subName: str | None = None
    cabinetid: int | None = None
    cabinetNo: str | None = None

    model_config = ConfigDict(from_attributes=True)

LevelPaginationResponse = PaginatedResponse[LevelResponse]