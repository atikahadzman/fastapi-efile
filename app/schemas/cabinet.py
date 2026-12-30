from pydantic import BaseModel, ConfigDict
from app.schemas.pagination import PaginatedResponse

class CabinetCreate(BaseModel):
    cabinetNo: str
    cabinetDesc: str
    categoryId: int
    subid: int


class CabinetUpdate(BaseModel):
    subName: str | None = None
    cabinetNo: str | None = None
    cabinetDesc: str | None = None
    categoryId: int | None = None
    subid: int | None = None
    

class CabinetResponse(BaseModel):
    cabinetid: int
    cabinetNo: str
    cabinetDesc: str
    categoryId: int
    categoryCode: str
    categoryName: str
    subid: int
    subName: str

    model_config = ConfigDict(from_attributes=True)

CabinetPaginationResponse = PaginatedResponse[CabinetResponse]