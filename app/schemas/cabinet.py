from pydantic import BaseModel, ConfigDict
from app.schemas.pagination import PaginatedResponse

class CabinetCreate(BaseModel):
    cabinetNo: str
    cabinetDesc: str
    categoryId: int
    subid: int


class CabinetUpdate(BaseModel):
    # subName: str | None = None
    cabinetNo: str | None = None
    cabinetDesc: str | None = None
    categoryId: int | None = None
    subid: int | None = None
    

class CabinetResponse(BaseModel):
    cabinetid: int
    cabinetNo: str | None = None
    cabinetDesc: str | None = None
    categoryId: int | None = None
    categoryCode: str | None = None
    categoryName: str | None = None
    subid: int | None = None
    subName: str | None = None

    model_config = ConfigDict(from_attributes=True)

CabinetPaginationResponse = PaginatedResponse[CabinetResponse]